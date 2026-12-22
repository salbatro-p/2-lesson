"""Additional distinct mathematical families; preserve initial candidate IDs."""
from copy import deepcopy
import sympy as s
from generate_all import generate
x=s.Symbol("x",real=True)
def diverse():
    originals=generate()
    templates={i["topic_id"]:i for i in originals}
    rows=[]
    for a in (2,3,4):
        for topic in ("m1_limits","m1_deriv_core","m2_sub","m2_sequences_series"):
            i=deepcopy(templates[topic])
            if topic=="m1_limits":
                f=s.sin(a*x)/x; F=s.Integer(a)
                prompt=s.latex(s.Limit(f,x,0))
                tr="Temel trigonometrik limiti kullanınız."; ar="استعمل النهاية المثلثية الأساسية."
                method="trig_limit"; mt="Trigonometrik limit"; ma="النهاية المثلثية"
                step=r"\lim_{u\to0}\frac{\sin u}{u}=1"
                kind="scalar"
                assert s.limit(f,x,0)==F
            elif topic=="m1_deriv_core":
                f=s.log(1+x*x)*a; F=s.diff(f,x)
                prompt=s.latex(s.Derivative(f,x))
                tr="Zincir kuralıyla türevi bulunuz."; ar="أوجد المشتقة باستعمال قاعدة السلسلة."
                method="chain"; mt="Zincir kuralı"; ma="قاعدة السلسلة"
                step=r"u=1+x^2,\quad u'=2x"
                kind="expression"
            elif topic=="m2_sub":
                f=2*a*x/(1+x*x); F=a*s.log(1+x*x)
                prompt=s.latex(s.Integral(f,x))
                tr="Değişken değiştirme ile integrali bulunuz."; ar="أوجد التكامل باستعمال التعويض."
                method="sub"; mt="Değişken değiştirme"; ma="التعويض"
                step=r"u=1+x^2,\quad du=2x\,dx"
                kind="antiderivative"
                assert s.simplify(s.diff(F,x)-f)==0
            else:
                n=s.Symbol("n",integer=True,positive=True)
                f=1/(n*(n+1))*a; F=s.Integer(a)
                prompt=s.latex(s.Sum(f,(n,1,s.oo)))
                tr="Teleskopik serinin toplamını bulunuz."; ar="أوجد مجموع المتسلسلة التلسكوبية."
                method="telescoping"; mt="Teleskopik seri"; ma="المتسلسلة التلسكوبية"
                step=s.latex(a/n-a/(n+1))
                kind="scalar"
                assert s.summation(f,(n,1,s.oo))==F
            C=kind=="antiderivative"
            i.update(id=f"{topic}_{a+6:03}",elo=1400+100*a,prompt_latex=prompt,prompt_tr=tr,prompt_ar=ar,correct_method=method,method_options=[dict(id=method,tr=mt,ar=ma),dict(id="ibp",tr="Kısmi integrasyon",ar="التكامل بالأجزاء"),dict(id="partial_frac",tr="Kısmi kesirler",ar="الكسور الجزئية")],answer_type=kind,canonical_expr=str(F).replace("**","^"),requires_plus_c=C,sample_components=[] if kind=="scalar" else [dict(points=[-2,-1.5,-1,-.5,.5,1,1.5,2])],rubric_steps=[dict(tr=tr,ar=ar)],solution_steps=[dict(latex=step,tr=tr,ar=ar),dict(latex=s.latex(F)+("+C" if C else ""),tr="Sonuç.",ar="النتيجة.")],hints=[dict(tr=mt,ar=ma)])
            rows.append(i)
    return originals+rows
