<script lang="ts">
  let { title }: { title: string } = $props();
</script>

<!-- Section label as the CV's orange tag. .node-anchor is what GitGraph aligns its node to. -->
<div class="section-head mb-5">
  <div class="commit-msg commit-main"></div>
  <h2 class="node-anchor tag">{title}</h2>
</div>
