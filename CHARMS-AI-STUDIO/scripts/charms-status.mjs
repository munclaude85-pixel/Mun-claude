#!/usr/bin/env node
// CHARMS production status manager.  Usage:
//   node scripts/charms-status.mjs new <project-slug> "<title>" [template A|B|C|D]
//   node scripts/charms-status.mjs set <project-slug> <01-09> ["note / approval text"]
//   node scripts/charms-status.mjs show [project-slug]
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const STAGES = { '01':'Assets received','02':'Footage audit','03':'Transcription completed','04':'Storyboard awaiting approval','05':'Editing in progress','06':'Preview ready','07':'Founder revisions','08':'Approved','09':'Final rendering completed' };
const TEMPLATES = { A:'CHARMS SCIENCE EXPLAINER', B:'CHARMS FOUNDER STORY', C:'CHARMS PRODUCT CONVERSION', D:'CHARMS VIRAL EDUCATION' };
const [cmd, slug, a, b] = process.argv.slice(2);
const file = s => path.join(ROOT, 'projects', s, 'status.json');
const load = s => { if (!fs.existsSync(file(s))) die(`Project "${s}" not found.`); return JSON.parse(fs.readFileSync(file(s), 'utf8')); };
const save = (s, d) => fs.writeFileSync(file(s), JSON.stringify(d, null, 2) + '\n');
function die(m) { console.error('✗ ' + m); process.exit(1); }
const now = () => new Date().toISOString();
const line = d => `${d.slug}  [${d.stage} ${STAGES[d.stage]}]  ${d.title}  (${d.template || 'no template'})`;

if (cmd === 'new') {
  if (!slug || !/^[a-z0-9][a-z0-9-]*$/.test(slug)) die('Give a lowercase-slug, e.g. 20261206-serum-science');
  const dir = path.join(ROOT, 'projects', slug);
  if (fs.existsSync(dir)) die('Project already exists.');
  for (const d of ['footage','transcript','storyboard','composition','assets','preview','qc']) fs.mkdirSync(path.join(dir, d), { recursive: true });
  const tpl = TEMPLATES[(b || '').toUpperCase()] || null;
  save(slug, { slug, title: a || slug, template: tpl, stage: '01', approved: null, history: [{ stage: '01', at: now(), note: 'Project created' }] });
  fs.writeFileSync(path.join(dir, 'BRIEF.md'), `# ${a || slug}\n- Product:\n- Objective (what should viewers do/feel?):\n- Template: ${tpl || '(to choose: A Science / B Founder Story / C Product Conversion / D Viral Education)'}\n- Platform: TikTok / Reels / Shorts\n- Must-say / must-show:\n- Claims to flag:\n- CTA:\n`);
  console.log('✓ Created projects/' + slug + '\n  Copy footage COPIES into projects/' + slug + '/footage/ (originals stay in raw-footage/).');
} else if (cmd === 'set') {
  const d = load(slug);
  if (!STAGES[a]) die('Stage must be 01-09.');
  if (a === '08') { if (d.stage !== '06' && d.stage !== '07' && d.stage !== '08') die('Approval (08) is only possible after a preview is ready (06).'); if (!b || b.trim().length < 3) die('Stage 08 requires the founder\'s exact approval words as the 4th argument.'); d.approved = { at: now(), text: b }; }
  if (a === '09' && !(d.approved && d.stage === '08')) die('BLOCKED: final render needs stage 08 (founder-approved preview) first. Never render final without explicit approval.');
  if (a !== '08' && a !== '09' && d.approved) d.approved = null; // any change after approval voids it
  d.stage = a; d.history.push({ stage: a, at: now(), note: b || '' }); save(slug, d);
  console.log('✓ ' + line(d));
} else if (cmd === 'show') {
  const dir = path.join(ROOT, 'projects');
  const list = slug ? [slug] : fs.readdirSync(dir).filter(n => fs.existsSync(file(n)));
  if (!list.length) console.log('(no projects yet)');
  list.forEach(s => { const d = load(s); console.log(line(d) + (d.approved ? '  ✔ approved' : '')); });
} else {
  console.log(Object.entries(STAGES).map(([k,v]) => `${k} — ${v}`).join('\n') + '\n\nCommands: new | set | show');
}
