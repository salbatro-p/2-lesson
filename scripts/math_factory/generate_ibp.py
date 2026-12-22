"""First verified candidate family. Not a complete release bank."""
import json
from pathlib import Path
import sympy as s
x=s.symbols("x", real=True)
def generate():
    items=[]
    for j,a in enumerate(range(2,9),1):
        f=x*s.exp(a*x)
        F=s.exp(a*x)*(a*x-1)/a**2
        assert s.simplify(s.diff(F,x)-f)==0
        items.append(dict(id=f"m2_ibp_{j:03}",course="mat2",topic_id="m2_ibp",elo=1100+100*j,
            mode_tags=["taktik","boss","nemesis","ironman"],
            prompt_latex=s.latex(s.Integral(f,x)),
            prompt_tr="Belirsiz integrali kısmi integrasyonla hesaplayınız.",
            prompt_ar="احسب التكامل غير المحدد بالتكامل بالأجزاء.",
            correct_method="ibp",
            method_options=[dict(id="ibp",tr="Kısmi İntegrasyon",ar="التكامل بالأجزاء"),dict(id="partial_frac",tr="Kısmi Kesirler",ar="الكسور الجزئية"),dict(id="trig_sub",tr="Trigonometrik Değişken Değiştirme",ar="التعويض المثلثي"),dict(id="long_division",tr="Polinom Bölmesi",ar="قسمة كثيرات الحدود")],
            answer_type="antiderivative",canonical_expr=str(F).replace("**","^"),requires_plus_c=True,
            sample_components=[dict(points=[-1,-.75,-.5,-.25,.25,.5,.75,1])],tolerance=1e-5,
            rubric_steps=[dict(tr="u=x seçilir.",ar="نختار u=x."),dict(tr="dv üstel fonksiyon olarak seçilir.",ar="نختار dv الدالة الأسية مضروبة في dx."),dict(tr="Kısmi integrasyon uygulanır ve C eklenir.",ar="نطبق التكامل بالأجزاء ونضيف ثابت التكامل.")],
            solution_steps=[dict(latex=r"u=x,\quad dv="+s.latex(s.exp(a*x))+r"\,dx",tr="Uygun parçaları seç.",ar="اختر الجزأين المناسبين."),dict(latex=r"du=dx,\quad v="+s.latex(s.exp(a*x)/a),tr="Türev ve integral al.",ar="احسب المشتقة والتكامل."),dict(latex=r"uv-\int v\,du",tr="Kısmi integrasyon formülü.",ar="صيغة التكامل بالأجزاء."),dict(latex=s.latex(F)+"+C",tr="Sonuç.",ar="النتيجة.")],
            trap_data=dict(has_trap=False,trap_line_index=None,trap_category=None,reason_tr="Çözüm geçerlidir.",reason_ar="الحل صحيح."),
            hints=[dict(tr="u=x seçersen türev basitleşir.",ar="اختيار u=x يبسط المشتقة.")]))
    return items
if __name__=="__main__":
    print(json.dumps(generate(),ensure_ascii=False,indent=2))
