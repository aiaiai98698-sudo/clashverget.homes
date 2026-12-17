import assert from 'node:assert/strict'
import {
  calculatePlanMetrics,
  estimateHorizonOutlay,
  estimateMonthlyTrafficGb,
  estimateOneTimeDurationMonths,
  estimateRenewalDiff,
  estimateShortDramaBudget,
  estimateSoftwarePlusSubscription,
  summarizeLedger
} from '../src/lib/subscriptionMath.ts'

// 1. Plan metrics: Guangsuyun 4 tiers + null safety
const gsySpeed = calculatePlanMetrics({
  priceCny: 25,
  trafficGb: 168,
  billingCycle: 'monthly',
  resetCycle: 'monthly'
})
assert.equal(gsySpeed.equivalentMonthlyCny, 25)
assert.equal(gsySpeed.nominalCostPerGb, 0.149)
assert.equal(gsySpeed.error, null)

const gsyLite = calculatePlanMetrics({
  priceCny: 99,
  trafficGb: 69,
  billingCycle: 'annual',
  resetCycle: 'monthly'
})
assert.equal(gsyLite.equivalentMonthlyCny, 8.25)
assert.equal(gsyLite.nominalCostPerGb, 0.12)

const gsy147 = calculatePlanMetrics({
  priceCny: 147,
  trafficGb: 247,
  billingCycle: 'one_time',
  resetCycle: 'one_time_total'
})
assert.equal(gsy147.equivalentMonthlyCny, null)
assert.equal(gsy147.nominalCostPerGb, 0.595)

const nullTraffic = calculatePlanMetrics({
  priceCny: 85.5,
  trafficGb: null,
  billingCycle: 'quarterly',
  resetCycle: 'monthly'
})
assert.equal(nullTraffic.nominalCostPerGb, null)
assert.ok(nullTraffic.error)

// 2. Ledger summary & renewal countdown
const ledger = summarizeLedger(
  [
    {
      id: '1',
      name: '光速云-轻量版',
      priceCny: 99,
      cycleMonths: 12,
      purchaseDate: '2026-12-01',
      renewalDate: '2027-12-01'
    },
    {
      id: '2',
      name: '备用一次性',
      priceCny: 147,
      cycleMonths: 0,
      purchaseDate: '2026-12-10',
      renewalDate: ''
    }
  ],
  '2026-12-17'
)
assert.equal(ledger.totalRecordedSpendCny, 246)
assert.equal(ledger.recurringMonthlyEquivalentCny, 8.25)
assert.equal(ledger.projectedAnnualSpendCny, 99)
assert.equal(ledger.upcomingRenewals[0].daysRemaining, 349)
assert.equal(ledger.upcomingRenewals[1].daysRemaining, null)

// 3. Annual horizon outlay + boundary guard
const h1 = estimateHorizonOutlay({ priceCny: 25, cycleMonths: 1, horizonMonths: 12 })
assert.equal(h1.totalOutlayCny, 300)
const hBad = estimateHorizonOutlay({ priceCny: -5, cycleMonths: 1, horizonMonths: 12 })
assert.ok(hBad.error)

// 4. Monthly traffic estimator
const tr = estimateMonthlyTrafficGb({
  webHoursPerDay: 2,
  videoHoursPerDay: 1,
  videoQuality: '1080p',
  aiDevGbPerMonth: 15,
  multiplier: 1
})
assert.equal(tr.baseGb, 84)
assert.equal(tr.billedGb, 84)
assert.ok(estimateMonthlyTrafficGb({ webHoursPerDay: -1, videoHoursPerDay: 0, videoQuality: '1080p', aiDevGbPerMonth: 0, multiplier: 1 }).error)

// 5. One-time traffic duration
const ot = estimateOneTimeDurationMonths({
  totalGb: 247,
  usedGb: 47,
  monthlyUsageGb: 20,
  multiplier: 1
})
assert.equal(ot.remainingGb, 200)
assert.equal(ot.estimatedMonths, 10)
assert.ok(estimateOneTimeDurationMonths({ totalGb: 247, usedGb: 247, monthlyUsageGb: 20, multiplier: 1 }).error)

// 6. Renewal diff
const ren = estimateRenewalDiff({
  currentMonthlyCostCny: 25,
  currentRemainingValueCny: 40,
  candidatePriceCny: 99,
  candidateMonths: 12
})
assert.equal(ren.candidateMonthlyCny, 8.25)
assert.equal(ren.annualDiffCny, -201)
assert.equal(ren.breakEvenMonths, 2.4)

// 7. Software + subscription total cost
const stk = estimateSoftwarePlusSubscription({
  softwareOneTimeCny: 20,
  softwareAnnualCny: 0,
  subscriptionPriceCny: 99,
  subscriptionCycleMonths: 12,
  horizonMonths: 12
})
assert.equal(stk.combinedTotalCny, 119)

// 8. Short drama budget calculator
const sd = estimateShortDramaBudget({
  episodes: 10,
  secondsPerEpisode: 60,
  retryFactor: 2.5,
  unitPricePerSecond: 0.8,
  membershipShareCost: 198,
  audioAndAssetCost: 80,
  laborAndEditingCost: 0
})
assert.equal(sd.finishedSeconds, 600)
assert.equal(sd.billedGenerationSeconds, 1500)
assert.equal(sd.videoGenerationCost, 1200)
assert.equal(sd.totalBudget, 1478)
assert.equal(sd.costPerEpisode, 147.8)
assert.ok(estimateShortDramaBudget({ episodes: 0, secondsPerEpisode: 60, retryFactor: 2, unitPricePerSecond: 1, membershipShareCost: 0, audioAndAssetCost: 0, laborAndEditingCost: 0 }).error)

console.log('[test-calculators] PASS: All 8 calculator modules and boundary assertions passed.')
