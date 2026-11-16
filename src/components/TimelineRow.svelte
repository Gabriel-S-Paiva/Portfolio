<script lang="ts">
  let {
    title,
    subtitle,
    note,
    date,
    commit,
  }: { title: string; subtitle: string; note?: string; date: string; commit: string } = $props();
</script>

<div class="timeline-row cv-entry" data-commit={commit}>
  <div class="commit-msg commit-branch"></div>
  <div class="flex justify-between items-baseline gap-4">
    <strong class="node-anchor block t-small text-[var(--text)] font-semibold">{title}</strong>
    <span class="font-[family-name:var(--font-mono)] t-micro text-[var(--dim)] whitespace-nowrap text-right">{date}</span>
  </div>
  <span class="t-caption text-[var(--dim)]">{subtitle}</span>
  {#if note}
    <p class="t-caption text-[var(--dim)] mt-1">{note}</p>
  {/if}
</div>
