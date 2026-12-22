"""Bilingual candidate families; not a complete release bank."""
import sympy as s
from generate_ibp import generate as ibp
x=s.symbols("x", real=True)
def generate():
    items=ibp()
    for topic in ("m1_limits","m1_deriv_core","m1_integrals_intro","m2_sub"):
        for j,a in enumerate(range(2,9),1):
            if topic=="m1_limits":
                f=(x**2-a**2)/(x-a)
                answer=2*a
                prompt=s.latex(s.Limit(f,x,a))
                tr="Limiti hesaplayınız."; ar="احسب النهاية."
                method="factor"; mt="Çarpanlara ayırma"; ma="التحليل إلى عوامل"
                step=s.latex(x+a); st="Ortak çarpanı sadeleştir."; sa="اختزل العامل المشترك."
                assert s.limit(f,x,a)==answer
                kind="scalar"
            elif topic=="m1_deriv_core":
                f=x**a+s.sin(x)
                answer=a*x**(a-1)+s.cos(x)
                prompt=s.latex(s.Derivative(f,x))
                tr="Fonksiyonun türevini bulunuz."; ar="أوجد مشتقة الدالة."
                method="derivative"; mt="Toplam ve kuvvet kuralları"; ma="قاعدتا الجمع والقوة"
                step=s.latex(answer); st="Terimleri ayrı ayrı türevle."; sa="اشتق كل حد على حدة."
                assert s.simplify(s.diff(f,x)-answer)==0
                kind="expression"
            elif topic=="m1_integrals_intro":
                f=a*x**2+2*x
                answer=a*x**3/3+x**2
                prompt=s.latex(s.Integral(f,x))
                tr="Belirsiz integrali hesaplayınız."; ar="احسب التكامل غير المحدد."
                method="power"; mt="Kuvvet kuralı"; ma="قاعدة القوة"
                step=s.latex(answer); st="Her terimin üssünü bir artır ve yeni üsse böl."; sa="زد أس كل حد بمقدار واحد واقسم على الأس الجديد."
                assert s.simplify(s.diff(answer,x)-f)==0
                kind="antiderivative"
            else:
                f=2*x*(x*x+1)**a
                answer=(x*x+1)**(a+1)/s.Integer(a+1)
                prompt=s.latex(s.Integral(f,x))
                tr="Değişken değiştirme ile integrali hesaplayınız."; ar="احسب التكامل بالتعويض."
                method="sub"; mt="Değişken değiştirme"; ma="التعويض"
                step=r"u=x^2+1,\quad du=2x\,dx"; st="İç fonksiyonu yeni değişken olarak seç."; sa="اختر الدالة الداخلية متغيرا جديدا."
                assert s.simplify(s.diff(answer,x)-f)==0
                kind="antiderivative"
            C=kind=="antiderivative"
            items.append(dict(id=f"{topic}_{j:03}",course="mat1" if topic.startswith("m1") else "mat2",topic_id=topic,elo=800+100*j,mode_tags=["taktik","boss","nemesis","ironman"],prompt_latex=prompt,prompt_tr=tr,prompt_ar=ar,correct_method=method,method_options=[dict(id=method,tr=mt,ar=ma),dict(id="ibp",tr="Kısmi integrasyon",ar="التكامل بالأجزاء"),dict(id="trig_sub",tr="Trigonometrik değişken değiştirme",ar="التعويض المثلثي")],answer_type=kind,canonical_expr=str(answer).replace("**","^"),requires_plus_c=C,sample_components=[] if kind=="scalar" else [dict(points=[-1,-.75,-.5,-.25,.25,.5,.75,1])],tolerance=1e-5,rubric_steps=[dict(tr=st,ar=sa)],solution_steps=[dict(latex=step,tr=st,ar=sa),dict(latex=s.latex(answer)+("+C" if C else ""),tr="Sonuç.",ar="النتيجة.")],trap_data=dict(has_trap=False,trap_line_index=None,trap_category=None,reason_tr="Çözüm geçerlidir.",reason_ar="الحل صحيح."),hints=[dict(tr=st,ar=sa)]))
    return items
