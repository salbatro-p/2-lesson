import sympy as s
from generate_more import generate as previous
x=s.symbols("x",real=True)
def generate():
    items=previous()
    for topic in ("m1_related_rates","m2_trig_sub","m2_arc_apps","m2_param_polar"):
        for j,a in enumerate(range(2,9),1):
            if topic=="m1_related_rates":
                ans=2*s.pi*a*3
                prompt=r"A=\pi r^2,\quad r="+str(a)+r",\quad dr/dt=3"
                tr="Dairenin alanının zamana göre değişim hızını bulunuz."; ar="أوجد معدل تغير مساحة الدائرة بالنسبة للزمن."
                method="rates"; mt="Zincir kuralı"; ma="قاعدة السلسلة"
                step=r"dA/dt=2\pi r\,dr/dt"
                st="Alanı zamana göre türevle."; sa="اشتق المساحة بالنسبة للزمن."
                assert s.diff(s.pi*x*x,x).subs(x,a)*3==ans
                kind="scalar"
            elif topic=="m2_trig_sub":
                f=1/s.sqrt(a*a-x*x); ans=s.asin(x/a)
                prompt=s.latex(s.Integral(f,x))+r",\quad |x|<"+str(a)
                tr="Trigonometrik değişken değiştirme ile integrali bulunuz."; ar="أوجد التكامل باستعمال التعويض المثلثي."
                method="trig_sub"; mt="Trigonometrik değişken değiştirme"; ma="التعويض المثلثي"
                step=r"x="+str(a)+r"\sin\theta"
                st="Sinüs dönüşümünü kullan."; sa="استعمل التعويض بدالة الجيب."
                assert s.simplify(s.diff(ans,x)-f)==0
                kind="antiderivative"
            elif topic=="m2_arc_apps":
                ans=s.sqrt(1+a*a)
                prompt=r"y="+str(a)+r"x,\quad 0\le x\le1"
                tr="Verilen eğrinin yay uzunluğunu bulunuz."; ar="أوجد طول قوس المنحنى المعطى."
                method="arc"; mt="Yay uzunluğu integrali"; ma="تكامل طول القوس"
                step=s.latex(s.Integral(s.sqrt(1+a*a),(x,0,1)))
                st="Bir artı türevin karesinin karekökünü integre et."; sa="كامل الجذر التربيعي لواحد زائد مربع المشتقة."
                assert s.integrate(s.sqrt(1+s.diff(a*x,x)**2),(x,0,1))==ans
                kind="scalar"
            else:
                ans=s.pi*a*a
                prompt=r"r(\theta)="+str(a)+r",\quad 0\le\theta\le2\pi"
                tr="Kutupsal eğrinin çevrelediği alanı bulunuz."; ar="أوجد المساحة المحصورة بالمنحنى القطبي."
                method="polar"; mt="Kutupsal alan integrali"; ma="تكامل المساحة القطبية"
                step=r"A=\frac12\int_0^{2\pi}r^2\,d\theta"
                st="Yarıçapın karesinin yarısını integre et."; sa="كامل نصف مربع نصف القطر."
                assert s.integrate(s.Rational(a*a,2),(x,0,2*s.pi))==ans
                kind="scalar"
            C=kind=="antiderivative"
            items.append(dict(id=f"{topic}_{j:03}",course="mat1" if topic.startswith("m1") else "mat2",topic_id=topic,elo=1000+100*j,mode_tags=["taktik","boss","nemesis","ironman"],prompt_latex=prompt,prompt_tr=tr,prompt_ar=ar,correct_method=method,method_options=[dict(id=method,tr=mt,ar=ma),dict(id="ibp",tr="Kısmi integrasyon",ar="التكامل بالأجزاء"),dict(id="partial_frac",tr="Kısmi kesirler",ar="الكسور الجزئية")],answer_type=kind,canonical_expr=str(ans).replace("**","^"),requires_plus_c=C,sample_components=[dict(points=[a*k/5 for k in (-4,-3,-2,-1,1,2,3,4)])] if C else [],tolerance=1e-5,rubric_steps=[dict(tr=st,ar=sa)],solution_steps=[dict(latex=step,tr=st,ar=sa),dict(latex=s.latex(ans)+("+C" if C else ""),tr="Sonuç.",ar="النتيجة.")],trap_data=dict(has_trap=False,trap_line_index=None,trap_category=None,reason_tr="Çözüm geçerlidir.",reason_ar="الحل صحيح."),hints=[dict(tr=st,ar=sa)]))
    return items
