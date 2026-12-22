import {describe,it,expect} from 'vitest';
import {compileSafe,equivalentAtSamples} from './safe-math';
const points=[-2,-1.5,-1,-.5,.5,1,1.5,2];
describe('safe AST',()=>{
  it.each(['a=1','x;2','[1,2]','{a:2}','x.foo','x[1]','import(2)','evaluate(2)','constructor(2)','toString(2)','random()','sin(1,2)','y','i','2!','2%3','x>2','x==2','true','"text"','1:3','f(x)=x','x and 2','sqrt(-1)','1/0','exp(1000)','', '1'.repeat(513)])('rejects %s',s=>{expect(()=>compileSafe(s)(1)).toThrow();});
  it.each([['x+x','2*x'],['(x+1)^2','x^2+2*x+1'],['sin(x)^2+cos(x)^2','1'],['ln(exp(x))','x'],['sqrt(x^2)','abs(x)'],['-(-x)','x'],['2x','2*x'],['log(e)','1'],['cos(-x)','cos(x)'],['sin(-x)','-sin(x)']])('matches %s', (a,b)=>expect(equivalentAtSamples(a,b,points)).toBe(true));
  it.each([['x','x+1'],['x^2','x'],['1/x','0'],['sqrt(x)','x'],['x','y'],['x','x/0']])('rejects mismatch %s',(a,b)=>expect(equivalentAtSamples(a,b,points)).toBe(false));
  it('rejects insufficient points',()=>expect(equivalentAtSamples('x','x',[1,2])).toBe(false));
  it('rejects invalid tolerance',()=>expect(equivalentAtSamples('x','x',points,1)).toBe(false));
});
