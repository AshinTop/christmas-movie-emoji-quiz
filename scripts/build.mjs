import { mkdir, copyFile, rm } from 'node:fs/promises';
import { QUESTION_BANK } from '../services/questionBank.js';
if (QUESTION_BANK.length < 10 || QUESTION_BANK.some(q => !q.emojis || !q.titleEn || !q.titleZh || !Array.isArray(q.acceptableAnswers) || !['Easy','Medium','Hard'].includes(q.difficulty))) throw new Error('Invalid question bank');
for (const [difficulty,min] of [['Easy',4],['Medium',4],['Hard',2]]) if (QUESTION_BANK.filter(q=>q.difficulty===difficulty).length<min) throw new Error('Insufficient '+difficulty+' questions');
const normalize = value => value.normalize('NFKC').toLowerCase().replace(/[\s\p{P}]/gu, '');
const clues = new Set(), aliases = new Map();
for (const q of QUESTION_BANK) {
  if (typeof q.emojis !== 'string' || !q.emojis.trim() || typeof q.titleEn !== 'string' || typeof q.titleZh !== 'string' || !q.acceptableAnswers.length || q.acceptableAnswers.some(a => typeof a !== 'string' || !normalize(a))) throw new Error('Malformed question: ' + q.titleEn);
  if (clues.has(q.emojis)) throw new Error('Duplicate emoji clue: ' + q.emojis);
  clues.add(q.emojis);
  for (const a of [q.titleEn, q.titleZh, ...q.acceptableAnswers]) {
    const key = normalize(a);
    if (!key || (aliases.has(key) && aliases.get(key) !== q)) throw new Error('Ambiguous answer: ' + a);
    aliases.set(key, q);
  }
}
const files=['index.html','quiz.css','quiz.js','services/questionBank.js'];
await rm('dist',{recursive:true,force:true});
await mkdir('dist/services',{recursive:true});
await Promise.all(files.map(file=>copyFile(file,'dist/'+file)));
console.log(`Built ${files.length} files; ${QUESTION_BANK.length} questions.`);
