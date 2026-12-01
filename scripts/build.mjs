import { mkdir, copyFile, rm } from 'node:fs/promises';
import { QUESTION_BANK } from '../services/questionBank.js';
if (QUESTION_BANK.length < 10 || QUESTION_BANK.some(q => !q.emojis || !q.titleEn || !q.titleZh || !Array.isArray(q.acceptableAnswers) || !['Easy','Medium','Hard'].includes(q.difficulty))) throw new Error('Invalid question bank');
for (const [difficulty,min] of [['Easy',4],['Medium',4],['Hard',2]]) if (QUESTION_BANK.filter(q=>q.difficulty===difficulty).length<min) throw new Error('Insufficient '+difficulty+' questions');
const files=['index.html','quiz.css','quiz.js','services/questionBank.js'];
await rm('dist',{recursive:true,force:true});
await mkdir('dist/services',{recursive:true});
await Promise.all(files.map(file=>copyFile(file,'dist/'+file)));
console.log(`Built ${files.length} files; ${QUESTION_BANK.length} questions.`);
