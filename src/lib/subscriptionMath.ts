export type BillingCycle =
  | 'monthly'
  | 'quarterly'
  | 'semiannual'
  | 'annual'
  | 'biennial'
  | 'triennial'
  | 'one_time'
  | 'free'
  | 'other'

export interface LedgerEntry {
  id: string
  name: string
  priceCny: number
  cycleMonths: number // 1, 3, 6, 12, 24, 36, or 0 for one-time
  purchaseDate: string // YYYY-MM-DD
  renewalDate: string // YYYY-MM-DD
}

export function cycleLabel(cycle: BillingCycle | number): string {
  if (typeof cycle === 'number') {
    if (cycle === 0) return '一次性'
    if (cycle === 1) return '月付'
    if (cycle === 3) return '季付'
    if (cycle === 6) return '半年付'
    if (cycle === 12) return '年付'
    if (cycle === 24) return '两年付'
    if (cycle === 36) return '三年付'
    return `${cycle}个月`
  }
  const map: Record<BillingCycle, string> = {
    monthly: '月付',
    quarterly: '季付',
    semiannual: '半年付',
    annual: '年付',
    biennial: '两年付',
    triennial: '三年付',
    one_time: '一次性',
    free: '免费',
    other: '其他周期'
  }
  return map[cycle] || '未知'
}

export function cycleToMonths(cycle: BillingCycle): number | null {
  switch (cycle) {
    case 'monthly':
      return 1
    case 'quarterly':
      return 3
    case 'semiannual':
      return 6
    case 'annual':
      return 12
    case 'biennial':
      return 24
    case 'triennial':
      return 36
    default:
      return null
  }
}

export function calculatePlanMetrics(params: {
  priceCny: number | null
  trafficGb: number | null
  billingCycle: BillingCycle
  resetCycle: string
}): {
  equivalentMonthlyCny: number | null
  nominalCostPerGb: number | null
  error: string | null
} {
  const { priceCny, trafficGb, billingCycle, resetCycle } = params
  if (priceCny === null || Number.isNaN(priceCny) || priceCny < 0) {
    return { equivalentMonthlyCny: null, nominalCostPerGb: null, error: '缺少有效付款金额' }
  }
  const months = cycleToMonths(billingCycle)
  const equivalentMonthlyCny =
    months && months > 0 ? Number((priceCny / months).toFixed(2)) : null

  if (trafficGb === null || Number.isNaN(trafficGb) || trafficGb <= 0) {
    return { equivalentMonthlyCny, nominalCostPerGb: null, error: '缺少明确流量额度，不计算单GB成本' }
  }

  if (billingCycle === 'one_time' || resetCycle === 'one_time_total') {
    return {
      equivalentMonthlyCny: null,
      nominalCostPerGb: Number((priceCny / trafficGb).toFixed(3)),
      error: null
    }
  }

  if (!months || resetCycle === 'unknown' || resetCycle === 'daily') {
    return {
      equivalentMonthlyCny,
      nominalCostPerGb: null,
      error: '周期或重置方式不明确，拒绝跨口径推算单GB成本'
    }
  }

  const totalNominalGb = resetCycle === 'monthly' ? trafficGb * months : trafficGb
  if (totalNominalGb <= 0) {
    return { equivalentMonthlyCny, nominalCostPerGb: null, error: '总流量无效' }
  }
  return {
    equivalentMonthlyCny,
    nominalCostPerGb: Number((priceCny / totalNominalGb).toFixed(3)),
    error: null
  }
}

export function summarizeLedger(entries: LedgerEntry[], referenceDateStr?: string): {
  totalRecordedSpendCny: number
  recurringMonthlyEquivalentCny: number
  projectedAnnualSpendCny: number
  upcomingRenewals: Array<LedgerEntry & { daysRemaining: number | null }>
} {
  const refTime = referenceDateStr ? Date.parse(referenceDateStr) : Date.now()
  let totalSpend = 0
  let monthlyEq = 0

  const upcoming = entries.map((e) => {
    const price = Number.isFinite(e.priceCny) && e.priceCny > 0 ? e.priceCny : 0
    totalSpend += price
    if (e.cycleMonths > 0) {
      monthlyEq += price / e.cycleMonths
    }
    let daysRemaining: number | null = null
    if (e.renewalDate) {
      const target = Date.parse(e.renewalDate)
      if (!Number.isNaN(target)) {
        daysRemaining = Math.ceil((target - refTime) / (1000 * 60 * 60 * 24))
      }
    }
    return { ...e, daysRemaining }
  })

  upcoming.sort((a, b) => {
    if (a.daysRemaining === null && b.daysRemaining === null) return 0
    if (a.daysRemaining === null) return 1
    if (b.daysRemaining === null) return -1
    return a.daysRemaining - b.daysRemaining
  })

  return {
    totalRecordedSpendCny: Number(totalSpend.toFixed(2)),
    recurringMonthlyEquivalentCny: Number(monthlyEq.toFixed(2)),
    projectedAnnualSpendCny: Number((monthlyEq * 12).toFixed(2)),
    upcomingRenewals: upcoming
  }
}

export function estimateHorizonOutlay(params: {
  priceCny: number
  cycleMonths: number
  horizonMonths: number
  discountFactor?: number
}): {
  periodsNeeded: number
  totalOutlayCny: number
  effectiveMonthlyCny: number
  error: string | null
} {
  const { priceCny, cycleMonths, horizonMonths, discountFactor = 1 } = params
  if (
    !Number.isFinite(priceCny) ||
    priceCny < 0 ||
    !Number.isFinite(cycleMonths) ||
    cycleMonths <= 0 ||
    !Number.isFinite(horizonMonths) ||
    horizonMonths <= 0 ||
    !Number.isFinite(discountFactor) ||
    discountFactor <= 0 ||
    discountFactor > 1
  ) {
    return {
      periodsNeeded: 0,
      totalOutlayCny: 0,
      effectiveMonthlyCny: 0,
      error: '输入参数无效：价格需≥0，付款周期与评估月数需>0，折扣系数需在(0, 1]之间'
    }
  }
  const periodsNeeded = Math.ceil(horizonMonths / cycleMonths)
  const totalOutlayCny = Number((periodsNeeded * priceCny * discountFactor).toFixed(2))
  const effectiveMonthlyCny = Number((totalOutlayCny / horizonMonths).toFixed(2))
  return { periodsNeeded, totalOutlayCny, effectiveMonthlyCny, error: null }
}

export function estimateMonthlyTrafficGb(params: {
  webHoursPerDay: number
  videoHoursPerDay: number
  videoQuality: '1080p' | '1440p' | '4k'
  aiDevGbPerMonth: number
  multiplier: number
}): {
  baseGb: number
  billedGb: number
  error: string | null
} {
  const { webHoursPerDay, videoHoursPerDay, videoQuality, aiDevGbPerMonth, multiplier } = params
  if (
    webHoursPerDay < 0 ||
    videoHoursPerDay < 0 ||
    aiDevGbPerMonth < 0 ||
    multiplier <= 0 ||
    [webHoursPerDay, videoHoursPerDay, aiDevGbPerMonth, multiplier].some((n) => !Number.isFinite(n))
  ) {
    return { baseGb: 0, billedGb: 0, error: '请输入非负使用时长与大于0的流量倍率' }
  }
  const videoGbPerHour = videoQuality === '4k' ? 7.0 : videoQuality === '1440p' ? 3.2 : 1.8
  const webGbPerHour = 0.25
  const baseGb = Number(
    ((webHoursPerDay * webGbPerHour + videoHoursPerDay * videoGbPerHour) * 30 + aiDevGbPerMonth).toFixed(1)
  )
  const billedGb = Number((baseGb * multiplier).toFixed(1))
  return { baseGb, billedGb, error: null }
}

export function estimateOneTimeDurationMonths(params: {
  totalGb: number
  usedGb: number
  monthlyUsageGb: number
  multiplier: number
}): {
  remainingGb: number
  estimatedMonths: number
  error: string | null
} {
  const { totalGb, usedGb, monthlyUsageGb, multiplier } = params
  if (
    !Number.isFinite(totalGb) ||
    !Number.isFinite(usedGb) ||
    !Number.isFinite(monthlyUsageGb) ||
    !Number.isFinite(multiplier) ||
    totalGb <= 0 ||
    usedGb < 0 ||
    usedGb >= totalGb ||
    monthlyUsageGb <= 0 ||
    multiplier <= 0
  ) {
    return {
      remainingGb: 0,
      estimatedMonths: 0,
      error: '请确保总流量>0、已用流量在[0, 总流量)区间、预计月用量>0且倍率>0'
    }
  }
  const remainingGb = Number((totalGb - usedGb).toFixed(1))
  const effectiveMonthly = monthlyUsageGb * multiplier
  const estimatedMonths = Number((remainingGb / effectiveMonthly).toFixed(1))
  return { remainingGb, estimatedMonths, error: null }
}

export function estimateRenewalDiff(params: {
  currentMonthlyCostCny: number
  currentRemainingValueCny: number
  candidatePriceCny: number
  candidateMonths: number
}): {
  candidateMonthlyCny: number
  annualDiffCny: number
  breakEvenMonths: number | null
  error: string | null
} {
  const { currentMonthlyCostCny, currentRemainingValueCny, candidatePriceCny, candidateMonths } = params
  if (
    currentMonthlyCostCny < 0 ||
    currentRemainingValueCny < 0 ||
    candidatePriceCny < 0 ||
    candidateMonths <= 0 ||
    [currentMonthlyCostCny, currentRemainingValueCny, candidatePriceCny, candidateMonths].some(
      (n) => !Number.isFinite(n)
    )
  ) {
    return {
      candidateMonthlyCny: 0,
      annualDiffCny: 0,
      breakEvenMonths: null,
      error: '请输入有效金额与大于0的候选周期月数'
    }
  }
  const candidateMonthlyCny = Number((candidatePriceCny / candidateMonths).toFixed(2))
  const annualDiffCny = Number(((candidateMonthlyCny - currentMonthlyCostCny) * 12).toFixed(2))
  const monthlySaving = currentMonthlyCostCny - candidateMonthlyCny
  const breakEvenMonths =
    monthlySaving > 0 && currentRemainingValueCny > 0
      ? Number((currentRemainingValueCny / monthlySaving).toFixed(1))
      : monthlySaving > 0
        ? 0
        : null
  return { candidateMonthlyCny, annualDiffCny, breakEvenMonths, error: null }
}

export function estimateSoftwarePlusSubscription(params: {
  softwareOneTimeCny: number
  softwareAnnualCny: number
  subscriptionPriceCny: number
  subscriptionCycleMonths: number
  horizonMonths: number
}): {
  softwareTotalCny: number
  subscriptionTotalCny: number
  combinedTotalCny: number
  combinedMonthlyCny: number
  error: string | null
} {
  const {
    softwareOneTimeCny,
    softwareAnnualCny,
    subscriptionPriceCny,
    subscriptionCycleMonths,
    horizonMonths
  } = params
  if (
    softwareOneTimeCny < 0 ||
    softwareAnnualCny < 0 ||
    subscriptionPriceCny < 0 ||
    subscriptionCycleMonths <= 0 ||
    horizonMonths <= 0 ||
    [softwareOneTimeCny, softwareAnnualCny, subscriptionPriceCny, subscriptionCycleMonths, horizonMonths].some(
      (n) => !Number.isFinite(n)
    )
  ) {
    return {
      softwareTotalCny: 0,
      subscriptionTotalCny: 0,
      combinedTotalCny: 0,
      combinedMonthlyCny: 0,
      error: '软件或订阅周期输入无效'
    }
  }
  const softwareYears = Math.ceil(horizonMonths / 12)
  const softwareTotalCny = Number((softwareOneTimeCny + softwareAnnualCny * softwareYears).toFixed(2))
  const subPeriods = Math.ceil(horizonMonths / subscriptionCycleMonths)
  const subscriptionTotalCny = Number((subPeriods * subscriptionPriceCny).toFixed(2))
  const combinedTotalCny = Number((softwareTotalCny + subscriptionTotalCny).toFixed(2))
  const combinedMonthlyCny = Number((combinedTotalCny / horizonMonths).toFixed(2))
  return {
    softwareTotalCny,
    subscriptionTotalCny,
    combinedTotalCny,
    combinedMonthlyCny,
    error: null
  }
}

export function estimateShortDramaBudget(params: {
  episodes: number
  secondsPerEpisode: number
  retryFactor: number
  unitPricePerSecond: number
  membershipShareCost: number
  audioAndAssetCost: number
  laborAndEditingCost: number
}): {
  finishedSeconds: number
  billedGenerationSeconds: number
  videoGenerationCost: number
  totalBudget: number
  costPerEpisode: number
  error: string | null
} {
  const {
    episodes,
    secondsPerEpisode,
    retryFactor,
    unitPricePerSecond,
    membershipShareCost,
    audioAndAssetCost,
    laborAndEditingCost
  } = params
  if (
    episodes <= 0 ||
    secondsPerEpisode <= 0 ||
    retryFactor < 1 ||
    unitPricePerSecond < 0 ||
    membershipShareCost < 0 ||
    audioAndAssetCost < 0 ||
    laborAndEditingCost < 0 ||
    [
      episodes,
      secondsPerEpisode,
      retryFactor,
      unitPricePerSecond,
      membershipShareCost,
      audioAndAssetCost,
      laborAndEditingCost
    ].some((n) => !Number.isFinite(n))
  ) {
    return {
      finishedSeconds: 0,
      billedGenerationSeconds: 0,
      videoGenerationCost: 0,
      totalBudget: 0,
      costPerEpisode: 0,
      error: '请检查输入：集数与单集秒数需>0，重试系数需≥1，各项费用需≥0'
    }
  }
  const finishedSeconds = Number((episodes * secondsPerEpisode).toFixed(1))
  const billedGenerationSeconds = Number((finishedSeconds * retryFactor).toFixed(1))
  const videoGenerationCost = Number((billedGenerationSeconds * unitPricePerSecond).toFixed(2))
  const totalBudget = Number(
    (videoGenerationCost + membershipShareCost + audioAndAssetCost + laborAndEditingCost).toFixed(2)
  )
  const costPerEpisode = Number((totalBudget / episodes).toFixed(2))
  return {
    finishedSeconds,
    billedGenerationSeconds,
    videoGenerationCost,
    totalBudget,
    costPerEpisode,
    error: null
  }
}
