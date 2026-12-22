import {it,expect} from 'vitest';
import {checkAnswer,type AnswerSpec,type AnswerKind} from './answer-check';
const points=[-2,-1.5,-1,-.5,.5,1,1.5,2];
const cases:[AnswerKind,string,string,boolean][]=[
 ['scalar','1/2','0.5',true],['scalar','x','0',false],['scalar','pi','3.141592653589793',true],['scalar','1/0','1',false],
 ['scalar_or_dne','DNE','dne',true],['scalar_or_dne','0','dne',false],['scalar_or_dne','2','2',true],
 ['interval','(0,1]','(0,1]',true],['interval','[0,1]','(0,1]',false],['interval','(-inf,2)','(-∞,2)',true],['interval','[-inf,2)','(-inf,2)',false],['interval','(2,1)','(2,1)',false],
 ['converge_diverge','converge','converge',true],['converge_diverge','diverge','converge',false],
 ['expression','2*x','x+x',true],['expression','x+1','x',false],
 ['antiderivative','x^2+5+C','x^2',true],['antiderivative','x^2','x^2',false],['antiderivative','x^3+C','x^2',false],['antiderivative','x^2+C+C','x^2',false]
];
it.each(cases)('%s: %s versus %s',(kind,input,canonical,expected)=>{
 const spec:AnswerSpec={kind,canonical,components:[points],tolerance:1e-7,requiresPlusC:kind==='antiderivative'};
 expect(checkAnswer(input,spec)).toBe(expected);
});
