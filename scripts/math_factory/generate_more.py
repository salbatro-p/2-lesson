import sympy as s
from generate_extended import generate as previous
x=s.symbols("x",real=True)
def generate():
    items=previous()
    for topic in ("m1_precalc","m1_extrema_mvt","m1_optimization","m2_volumes","m2_sequences_series"):
        for j,a in enumerate(range(2,9),1):
            if topic=="m1_precalc":
                f=(x-a)**2+1; ans=a
                prompt=s.latex(f)+r",\quad x_{\min}=?"
                tr="Parabolün tepe noktasının x koordinatını bulunuz."; ar="أوجد الإحداثي السيني لرأس القطع المكافئ."
                method="vertex"; mt="Tepe noktası biçimi"; ma="صيغة الرأس"
                step=r"(x-"+str(a)+r")^2\geq0"
                st="Kare terimin sıfır olduğu noktayı bul."; sa="أوجد النقطة التي ينعدم عندها الحد المربع."
                assert f.subs(x,ans)==1
            elif topic=="m1_extrema_mvt":
                f=x**2; ans=s.Rational(a,2)
                prompt=s.latex(f)+r",\quad [0,"+str(a)+r"]"
                tr="Ortalama değer teoremini sağlayan c değerini bulunuz."; ar="أوجد قيمة c التي تحقق مبرهنة القيمة المتوسطة."
                method="mvt"; mt="Ortalama değer teoremi"; ma="مبرهنة القيمة المتوسطة"
                step=r"2c="+str(a)
                st="Türevi sekant eğimine eşitle."; sa="ساو المشتقة بميل القاطع."
                assert s.diff(f,x).subs(x,ans)==(f.subs(x,a)-f.subs(x,0))/a
            elif topic=="m1_optimization":
                ans=s.Integer(a); f=x*(2*a-x)
                prompt=r"P="+str(4*a)+r",\quad A=xy"
                tr="Çevresi verilen dikdörtgenin alanını en büyük yapan x kenarını bulunuz."; ar="أوجد طول الضلع x الذي يعظم مساحة مستطيل محيطه المعطى."
                method="optimize"; mt="Alan optimizasyonu"; ma="تعظيم المساحة"
                step=s.latex(s.diff(f,x))+r"=0"
                st="Çevre koşuluyla alanı tek değişkene indir."; sa="استعمل شرط المحيط للتعبير عن المساحة بمتغير واحد."
                assert s.diff(f,x).subs(x,ans)==0 and s.diff(f,x,2)<0
            elif topic=="m2_volumes":
                f=a*x; ans=s.pi*a*a/3
                prompt=s.latex(f)+r",\quad 0\le x\le1"
                tr="Eğri ile x ekseni arasındaki bölgeyi x ekseni etrafında döndürün. Hacmi bulunuz."; ar="أدر المنطقة بين المنحنى ومحور x حول محور x وأوجد الحجم."
                method="disk"; mt="Disk yöntemi"; ma="طريقة الأقراص"
                step=s.latex(s.pi*s.Integral(f*f,(x,0,1)))
                st="Kesit alanı pi çarpı yarıçapın karesidir."; sa="مساحة المقطع تساوي باي مضروبة في مربع نصف القطر."
                assert s.integrate(s.pi*f*f,(x,0,1))==ans
            else:
                ans=s.Rational(a,a-1)
                n=s.Symbol("n",integer=True,nonnegative=True)
                prompt=s.latex(s.Sum(s.Rational(1,a)**n,(n,0,s.oo)))
                tr="Geometrik serinin toplamını bulunuz."; ar="أوجد مجموع المتسلسلة الهندسية."
                method="geometric"; mt="Geometrik seri"; ma="المتسلسلة الهندسية"
                step=s.latex(1/(1-s.Rational(1,a)))
                st="Oran mutlak değerce birden küçüktür."; sa="القيمة المطلقة للنسبة أصغر من واحد."
                assert s.summation(s.Rational(1,a)**n,(n,0,s.oo))==ans
            items.append(dict(id=f"{topic}_{j:03}",course="mat1" if topic.startswith("m1") else "mat2",topic_id=topic,elo=900+100*j,mode_tags=["taktik","boss","nemesis","ironman"],prompt_latex=prompt,prompt_tr=tr,prompt_ar=ar,correct_method=method,method_options=[dict(id=method,tr=mt,ar=ma),dict(id="ibp",tr="Kısmi integrasyon",ar="التكامل بالأجزاء"),dict(id="partial_frac",tr="Kısmi kesirler",ar="الكسور الجزئية")],answer_type="scalar",canonical_expr=str(ans).replace("**","^"),requires_plus_c=False,sample_components=[],tolerance=1e-5,rubric_steps=[dict(tr=st,ar=sa)],solution_steps=[dict(latex=step,tr=st,ar=sa),dict(latex=s.latex(ans),tr="Sonuç.",ar="النتيجة.")],trap_data=dict(has_trap=False,trap_line_index=None,trap_category=None,reason_tr="Çözüm geçerlidir.",reason_ar="الحل صحيح."),hints=[dict(tr=st,ar=sa)]))
    return items
