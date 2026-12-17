<script setup lang="ts">
import ReportFrame from './ReportFrame.vue'
</script>

<template>
  <ReportFrame
    title="Clash 代理订阅通用网络链路原理示意（非具体品牌物理拓扑）"
    data-status-label="通用技术原理示意"
    status-tone="neutral"
    observed-at="2026-12-17"
    source-label="网络协议与代理客户端通用架构说明；不代表任何具体机场物理机房或运营商关系"
    :limitations="[
      '虚线表示未核实物理路由或随节点策略动态变化的链路，不作为专线直连保证。',
      '客户端内核决定本地协议解析与分流规则，机场订阅提供远端节点配置与认证凭据。'
    ]"
  >
    <div class="svg-scroll">
      <svg
        width="760"
        height="210"
        viewBox="0 0 760 210"
        role="img"
        aria-label="Clash订阅网络链路原理图：用户设备经客户端内核与规则分流后，通过中转或专线到达出口节点及目标服务"
        style="max-width: 100%; height: auto; display: block;"
      >
        <defs>
          <marker id="arrow-solid" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
            <path d="M0,0 L8,4 L0,8 Z" fill="#8CA9D6" />
          </marker>
          <marker id="arrow-dash" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
            <path d="M0,0 L8,4 L0,8 Z" fill="#E7B96B" />
          </marker>
        </defs>

        <!-- Grid lines -->
        <line x1="0" y1="70" x2="760" y2="70" stroke="#29374B" stroke-width="1" />
        <line x1="0" y1="140" x2="760" y2="140" stroke="#29374B" stroke-width="1" />

        <!-- Node 1: User Device -->
        <rect x="16" y="46" width="116" height="54" rx="6" fill="#1E2B40" stroke="#334155" />
        <text x="74" y="69" text-anchor="middle" fill="#F1F5F9" font-size="13" font-weight="600">用户终端设备</text>
        <text x="74" y="88" text-anchor="middle" fill="#B3C0D1" font-size="11">系统代理 / TUN</text>

        <!-- Node 2: Client Core -->
        <rect x="168" y="46" width="132" height="54" rx="6" fill="#1E2B40" stroke="#8CA9D6" />
        <text x="234" y="69" text-anchor="middle" fill="#F1F5F9" font-size="13" font-weight="600">客户端与内核</text>
        <text x="234" y="88" text-anchor="middle" fill="#B3C0D1" font-size="11">Mihomo / sing-box</text>

        <!-- Node 3: Entry / Relay -->
        <rect x="336" y="46" width="132" height="54" rx="6" fill="#1E2B40" stroke="#E7B96B" />
        <text x="402" y="69" text-anchor="middle" fill="#F1F5F9" font-size="13" font-weight="600">接入入口 / 调度</text>
        <text x="402" y="88" text-anchor="middle" fill="#E7B96B" font-size="11">中转 / BGP / 专线</text>

        <!-- Node 4: Exit Node -->
        <rect x="504" y="46" width="112" height="54" rx="6" fill="#1E2B40" stroke="#54C6A0" />
        <text x="560" y="69" text-anchor="middle" fill="#F1F5F9" font-size="13" font-weight="600">落地出口节点</text>
        <text x="560" y="88" text-anchor="middle" fill="#B3C0D1" font-size="11">地区 IP / ASN</text>

        <!-- Node 5: Target Service -->
        <rect x="646" y="46" width="98" height="54" rx="6" fill="#1E2B40" stroke="#334155" />
        <text x="695" y="69" text-anchor="middle" fill="#F1F5F9" font-size="13" font-weight="600">目标服务</text>
        <text x="695" y="88" text-anchor="middle" fill="#B3C0D1" font-size="11">网页 / AI / 视频</text>

        <!-- Direct Branch -->
        <rect x="336" y="132" width="132" height="44" rx="6" fill="#172235" stroke="#334155" />
        <text x="402" y="158" text-anchor="middle" fill="#B3C0D1" font-size="12">直连分流 (DIRECT)</text>

        <!-- Connections -->
        <line x1="132" y1="73" x2="164" y2="73" stroke="#8CA9D6" stroke-width="1.8" marker-end="url(#arrow-solid)" />
        <line x1="300" y1="73" x2="332" y2="73" stroke="#8CA9D6" stroke-width="1.8" marker-end="url(#arrow-solid)" />
        <line x1="468" y1="73" x2="500" y2="73" stroke="#E7B96B" stroke-width="1.8" stroke-dasharray="5,4" marker-end="url(#arrow-dash)" />
        <line x1="616" y1="73" x2="642" y2="73" stroke="#8CA9D6" stroke-width="1.8" marker-end="url(#arrow-solid)" />
        <path d="M234 100 L234 154 L332 154" fill="none" stroke="#8CA9D6" stroke-width="1.4" stroke-dasharray="3,3" marker-end="url(#arrow-solid)" />

        <!-- Legend -->
        <line x1="16" y1="194" x2="46" y2="194" stroke="#8CA9D6" stroke-width="2" />
        <text x="54" y="198" fill="#B3C0D1" font-size="11">本地分流 / 常规连接</text>
        <line x1="190" y1="194" x2="220" y2="194" stroke="#E7B96B" stroke-width="2" stroke-dasharray="5,4" />
        <text x="228" y="198" fill="#B3C0D1" font-size="11">服务商接入段（实际路线随品牌与时段变化，无实测不标注城市）</text>
      </svg>
    </div>
  </ReportFrame>
</template>

<style scoped>
.svg-scroll {
  overflow-x: auto;
}
</style>
