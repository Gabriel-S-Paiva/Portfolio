<script lang="ts">
  import SectionHead from './SectionHead.svelte';
  import { skillGroups } from '../lib/skills';
</script>

<section id="skills" class="gitline max-w-[900px] mx-auto py-15 px-7 border-t border-[var(--line)]" data-subitems=".skill-group" data-commit='git commit -m "feat: skills"'>
  <SectionHead title="Skills" />

  <div class="card flex flex-col gap-5">
    {#each skillGroups as group}
      <div class="skill-group cv-entry" data-commit={group.commit}>
        <div class="commit-msg commit-branch"></div>
        <h3 class="node-anchor t-small font-semibold text-[var(--text)] mb-1">
          {group.title}
        </h3>
        <ul class="meta-list !font-[family-name:var(--font-body)] !text-[length:var(--text-caption)]">
          {#each group.skills as skill}
            <li>{skill}</li>
          {/each}
        </ul>
      </div>
    {/each}
  </div>
</section>