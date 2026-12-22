import {it,expect} from 'vitest';
import {fresh,decode,finish} from './progression';
it('empty storage',()=>expect(decode(null)).toEqual(fresh()));
it('corrupt storage',()=>expect(decode('{')).toEqual(fresh()));
it('unknown version',()=>expect(decode('{"version":2,"best":9,"sessions":1}')).toEqual(fresh()));
it('negative score invalid',()=>expect(decode('{"version":1,"best":-1,"sessions":1}')).toEqual(fresh()));
it('roundtrip',()=>expect(decode(JSON.stringify(finish(fresh(),4)))).toEqual({version:1,best:4,sessions:1}));
it('retains best',()=>expect(finish(finish(fresh(),8),2)).toEqual({version:1,best:8,sessions:2}));
it('invalid score ignored',()=>expect(finish(fresh(),NaN)).toEqual(fresh()));
