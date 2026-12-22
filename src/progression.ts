import {z} from 'zod';
const Schema=z.object({version:z.literal(1),best:z.number().int().nonnegative(),sessions:z.number().int().nonnegative()}).strict();
export type Progress=z.infer<typeof Schema>;
export const KEY='calcforge.progress.v1';
export const fresh=():Progress=>({version:1,best:0,sessions:0});
export function decode(raw:string|null):Progress{try{return Schema.parse(JSON.parse(raw??'null'));}catch{return fresh();}}
export function finish(p:Progress,score:number):Progress{if(!Number.isSafeInteger(score)||score<0)return p;return {...p,best:Math.max(p.best,score),sessions:p.sessions+1};}
export function load():Progress{try{return decode(localStorage.getItem(KEY));}catch{return fresh();}}
export function save(p:Progress):boolean{try{localStorage.setItem(KEY,JSON.stringify(p));return true;}catch{return false;}}
