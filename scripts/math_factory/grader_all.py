"""Candidate grader variants; final-line errors only."""
import sympy as s
from diversity import diverse as generate
from grader_variants import variants as ibp_variants
x=s.Symbol("x",real=True)
def variants():
    rows=ibp_variants()
    for item in generate():
        if item["topic_id"]=="m2_ibp": continue
        F=s.sympify(item["canonical_expr"].replace("^","**"),locals={"x":x,"abs":s.Abs})
        anti=item["requires_plus_c"]
        wrong=F+x if anti else F+1
        category="extra_variable_term" if anti else "extra_constant"
        if item["topic_id"]=="m1_deriv_core" and int(item["id"].split("_")[-1])>=8:
            wrong=F/2
            category="missing_chain_factor"
        elif item["topic_id"]=="m2_sub" and int(item["id"].split("_")[-1])>=8:
            wrong=2*F
            category="substitution_factor"
        for flawed in (False,True):
            answer=wrong if flawed else F
            steps=[dict(step) for step in item["solution_steps"]]
            if flawed:
                steps[-1]["latex"]=s.latex(answer)+("+C" if anti else "")
            rows.append(dict(id=item["id"]+("_flawed" if flawed else "_valid"),question_id=item["id"],steps=steps,has_trap=flawed,trap_line_index=len(steps)-1 if flawed else None,trap_category=category if flawed else None,reason_tr=({"missing_chain_factor":"Zincir kuralındaki 2 çarpanı eksik.","substitution_factor":"Değişken dönüşümünde 2 çarpanı yanlış bırakılmış."}.get(category,"Fazladan x terimi türevi değiştirir." if anti else "Sonuca gerekçesiz 1 eklenmiştir.")) if flawed else "Tüm adımlar geçerlidir.",reason_ar=({"missing_chain_factor":"عامل 2 من قاعدة السلسلة مفقود.","substitution_factor":"أبقي عامل 2 خطأ بعد التعويض."}.get(category,"الحد x الإضافي يغير المشتقة." if anti else "أضيف العدد 1 إلى النتيجة دون مبرر.")) if flawed else "جميع الخطوات صحيحة.",candidate_expr=str(answer)))
    return rows
