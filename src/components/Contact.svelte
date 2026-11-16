<script lang="ts">
  import SectionHead from './SectionHead.svelte';
</script>

<section id="contact" class="gitline max-w-[900px] mx-auto py-15 px-7 border-t border-[var(--line)]" data-commit='git commit -m "feat: contact"'>
  <SectionHead title="Contact" />

  <div class="flex gap-[var(--card-gap)] flex-wrap">
    <a href="mailto:mr.sousapaiva@gmail.com" class="card flex-1 min-w-[180px] group">
      <div class="t-label text-[var(--dim)] mb-2">Email</div>
      <div class="link text-sm break-all group-hover:underline">mr.sousapaiva@gmail.com</div>
    </a>
    <a href="https://github.com/Gabriel-S-Paiva" target="_blank" rel="noopener" class="card flex-1 min-w-[180px] group">
      <div class="t-label text-[var(--dim)] mb-2">GitHub</div>
      <div class="link text-sm break-all group-hover:underline">Gabriel-S-Paiva</div>
    </a>
    <a href="https://linkedin.com/in/gabriel-s-paiva" target="_blank" rel="noopener" class="card flex-1 min-w-[180px] group">
      <div class="t-label text-[var(--dim)] mb-2">LinkedIn</div>
      <div class="link text-sm break-all group-hover:underline">gabriel-s-paiva</div>
    </a>
  </div>
</section>