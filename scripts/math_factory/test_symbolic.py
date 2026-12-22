import pytest
import sympy as s
x = s.symbols("x", real=True)

@pytest.mark.parametrize("a", range(2, 9))
def test_polynomial_antiderivative(a):
    f = x**a + 3*x
    F = x**(a+1)/s.Integer(a+1) + 3*x**2/2
    assert s.simplify(s.diff(F,x)-f) == 0

@pytest.mark.parametrize("a", range(2, 9))
def test_exponential_limit(a):
    assert s.limit((s.exp(a*x)-1)/x,x,0) == a

@pytest.mark.parametrize("a", range(2, 9))
def test_integration_by_parts(a):
    F = s.exp(a*x)*(a*x-1)/a**2
    assert s.simplify(s.diff(F,x)-x*s.exp(a*x)) == 0

def test_improper_internal_pole():
    t = s.symbols("t", positive=True)
    assert s.limit(s.integrate(1/x**2,(x,t,1)),t,0,dir="+") == s.oo
    assert s.limit(s.integrate(1/x**2,(x,-1,-t)),t,0,dir="+") == s.oo
