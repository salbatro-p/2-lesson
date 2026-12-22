"""Additional candidate families, with explicit symbolic checks."""
import sympy as s
from generate_candidates import generate as previous
x=s.symbols("x",real=True)
def generate():
    items=previous()
    for topic in ("m1_lhopital","m2_partial_frac","m2_improper","m2_power_taylor"):
        for j,a in enumerate(range(2,9),1):
            if topic=="m1_lhopital":
                f=(s.exp(a*x)-1-a*x)/x**2
                ans=s.Rational(a*a,2)
                prompt=s.latex(s.Limit(f,x,0))
                tr="L'Hôpital kuralıyla limiti hesaplayınız."; ar="احسب النهاية باستعمال قاعدة لوبيتال."
                method="lhopital"; mt="L'Hôpital kuralı"; ma="قاعدة لوبيتال"
                st="Pay ve paydayı iki kez ayrı ayrı türevle."; sa="اشتق البسط والمقام كل منهما على حدة مرتين."
                step=s.latex(s.Limit(a*a*s.exp(a*x)/2,x,0))
                kind="scalar"
                assert s.limit(f,x,0)==ans
            elif topic=="m2_partial_frac":
                f=1/(x*(x+a))
                ans=(s.log(s.Abs(x))-s.log(s.Abs(x+a)))/a
                prompt=s.latex(s.Integral(f,x))
                tr="Kısmi kesirlerle integrali hesaplayınız."; ar="احسب التكامل بالكسور الجزئية."
                method="partial_frac"; mt="Kısmi kesirler"; ma="الكسور الجزئية"
                st="Rasyonel fonksiyonu iki basit kesre ayır."; sa="فكك الدالة الكسرية إلى كسرين بسيطين."
                step=s.latex(1/(a*x)-1/(a*(x+a)))
                kind="antiderivative"
                for q in (-a-1,-s.Rational(a,2),1):
                    assert s.simplify((s.diff(ans,x)-f).subs(x,q))==0
            elif topic=="m2_improper":
                f=x**(-a)
                ans=s.Rational(1,a-1)
                prompt=s.latex(s.Integral(f,(x,1,s.oo)))
                tr="Genelleştirilmiş integrali hesaplayınız."; ar="احسب التكامل غير الصحيح."
                method="improper_limit"; mt="Üst sınır limiti"; ma="نهاية الحد الأعلى"
                st="Üst sınırı t ile değiştir ve sonsuza götür."; sa="استبدل الحد الأعلى بالمتغير t ثم خذ النهاية عند اللانهاية."
                t=s.Symbol("t",positive=True)
                step=s.latex(s.Limit(s.integrate(f,(x,1,t)),t,s.oo))
                kind="scalar"
                assert s.integrate(f,(x,1,s.oo))==ans
            else:
                f=s.exp(a*x)
                ans=s.Add(*( (a*x)**k/s.factorial(k) for k in range(4)))
                prompt=s.latex(f)+r",\quad P_3(x),\quad x_0=0"
                tr="Üçüncü dereceden Maclaurin polinomunu bulunuz."; ar="أوجد كثيرة حدود ماكلوران من الدرجة الثالثة."
                method="taylor"; mt="Maclaurin açılımı"; ma="متسلسلة ماكلوران"
                st="İlk dört Taylor katsayısını hesapla."; sa="احسب معاملات تايلور الأربعة الأولى."
                step=r"P_3(x)=\sum_{k=0}^{3}\frac{f^{(k)}(0)}{k!}x^k"
                kind="expression"
                assert s.expand(s.series(f,x,0,4).removeO()-ans)==0
            C=kind=="antiderivative"
            points=[dict(points=[-a-k/8 for k in range(1,9)]),dict(points=[-a*k/9 for k in range(1,9)]),dict(points=[k/8 for k in range(1,9)])] if C else ([] if kind=="scalar" else [dict(points=[-1,-.75,-.5,-.25,.25,.5,.75,1])])
            items.append(dict(id=f"{topic}_{j:03}",course="mat1" if topic.startswith("m1") else "mat2",topic_id=topic,elo=1200+100*j,mode_tags=["taktik","boss","nemesis","ironman"],prompt_latex=prompt,prompt_tr=tr,prompt_ar=ar,correct_method=method,method_options=[dict(id=method,tr=mt,ar=ma),dict(id="ibp",tr="Kısmi integrasyon",ar="التكامل بالأجزاء"),dict(id="trig_sub",tr="Trigonometrik değişken değiştirme",ar="التعويض المثلثي")],answer_type=kind,canonical_expr=str(ans).replace("**","^").replace("Abs(","abs("),requires_plus_c=C,sample_components=points,tolerance=1e-5,rubric_steps=[dict(tr=st,ar=sa)],solution_steps=[dict(latex=step,tr=st,ar=sa),dict(latex=s.latex(ans)+("+C" if C else ""),tr="Sonuç.",ar="النتيجة.")],trap_data=dict(has_trap=False,trap_line_index=None,trap_category=None,reason_tr="Çözüm geçerlidir.",reason_ar="الحل صحيح."),hints=[dict(tr=st,ar=sa)]))
    return items
