"""Independent worked-solution variants for the integration-by-parts family."""
import sympy as s
from generate_ibp import generate
x=s.Symbol("x",real=True)
def variants():
    result=[]
    for item in generate():
        a=int(item["id"].split("_")[-1])+1
        F=s.exp(a*x)*(a*x-1)/a**2
        wrong=s.exp(a*x)*(a*x+1)/a**2
        for flawed in (False,True):
            answer=wrong if flawed else F
            steps=[dict(latex=r"u=x,\quad dv="+s.latex(s.exp(a*x))+r"\,dx",tr="Parçaları seç.",ar="اختر الجزأين."),
                   dict(latex=r"du=dx,\quad v="+s.latex(s.exp(a*x)/a),tr="Türev ve integral.",ar="المشتقة والتكامل."),
                   dict(latex=r"uv-\int v\,du",tr="Kısmi integrasyon formülü.",ar="صيغة التكامل بالأجزاء."),
                   dict(latex=s.latex(answer)+"+C",tr="Sonuç.",ar="النتيجة.")]
            result.append(dict(id=item["id"]+("_flawed" if flawed else "_valid"),question_id=item["id"],steps=steps,has_trap=flawed,trap_line_index=3 if flawed else None,trap_category="sign" if flawed else None,reason_tr="İkinci terimin işareti eksi olmalı." if flawed else "Tüm adımlar geçerlidir.",reason_ar="يجب أن تكون إشارة الحد الثاني سالبة." if flawed else "جميع الخطوات صحيحة.",candidate_expr=str(answer)))
    return result
