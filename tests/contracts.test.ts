import {describe,it,expect} from 'vitest';
import {BankSchema,ItemSchema} from '../src/bank-schema';
describe('contract rejection',()=>{it('rejects empty bank',()=>expect(BankSchema.safeParse([]).success).toBe(false));it('rejects incomplete item',()=>expect(ItemSchema.safeParse({id:'m1_limits_001'}).success).toBe(false));it('rejects non-array bank',()=>expect(BankSchema.safeParse({}).success).toBe(false));});
