import {compileSafe,equivalentAtSamples} from './safe-math';
export type AnswerKind='scalar'|'scalar_or_dne'|'expression'|'antiderivative'|'interval'|'converge_diverge';
export interface AnswerSpec {kind:AnswerKind; canonical:string; components:number[][]; tolerance:number; requiresPlusC?:boolean}
const close=(a:number,b:number,t:number)=>Math.abs(a-b)<=t*Math.max(1,Math.abs(b));
const token=(s:string)=>s.trim().toLowerCase();
function interval(s:string):string|null {
 const m=s.trim().match(/^(\[|\()\s*([^,]+),\s*([^,]+)\s*(\]|\))$/);
 if(!m)return null;
 const endpoint=(v:string)=>{const t=token(v);if(t==='-inf'||t==='-∞')return -Infinity;if(t==='inf'||t==='+inf'||t==='∞'||t==='+∞')return Infinity;if(/\bx\b/.test(t))throw Error('Variable endpoint');return compileSafe(t)(0);};
 const a=endpoint(m[2]!),b=endpoint(m[3]!);
 if(a>=b||(a===-Infinity&&m[1]!=='(')||(b===Infinity&&m[4]!==')'))return null;
 return JSON.stringify([m[1],String(a),String(b),m[4]]);
}
export function checkAnswer(input:string,spec:AnswerSpec):boolean {
 if(input.length>512||!Number.isFinite(spec.tolerance)||spec.tolerance<=0||spec.tolerance>1e-5)return false;
 try {
 const {kind,canonical,components,tolerance:t}=spec;
 if(kind==='interval'){const a=interval(input);return a!==null&&a===interval(canonical);}
 if(kind==='converge_diverge')return ['converge','diverge'].includes(token(input))&&token(input)===token(canonical);
 if(kind==='scalar_or_dne'&&token(canonical)==='dne')return token(input)==='dne';
 if(kind==='scalar'||kind==='scalar_or_dne'){
 if(/\bx\b/.test(input)||/\bx\b/.test(canonical))return false;
 return close(compileSafe(input)(0),compileSafe(canonical)(0),t);
 }
 if(!components.length||components.some(p=>new Set(p).size<8||!p.every(Number.isFinite)))return false;
 if(kind==='expression')return components.every(p=>equivalentAtSamples(input,canonical,p,t));
 if(kind==='antiderivative'){
 const suffix=/\+\s*C\s*$/;
 if(spec.requiresPlusC&&!suffix.test(input))return false;
 const f=compileSafe(input.replace(suffix,'')),g=compileSafe(canonical.replace(suffix,''));
 return components.every(p=>{const offset=f(p[0]!)-g(p[0]!);return p.every(x=>close(f(x)-g(x),offset,t));});
 }
 return false;
 }catch{return false;}
}
