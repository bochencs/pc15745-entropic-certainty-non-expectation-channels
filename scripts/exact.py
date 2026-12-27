"""Independent exact checks on the Heisenberg maps in PC15745/DEFORMED.md."""

import sympy as s

h, k = s.symbols("h k", positive=True)
x = (2 - h, 2 + k)
t = tuple(2 / xi - 1 for xi in x)
value = 2 * sum(x) - h


def first(a):
    blocks = [a[i:i+2, i:i+2] for i in (0, 2)]
    return s.diag(*(q * b + (1-q) * b.trace() * s.eye(2) / 2
                    for b, q in zip(blocks, t)))


def second(a):
    blocks = [a[i:i+2, i:i+2] for i in (0, 2)]
    common = sum(xi * b.trace() for xi, b in zip(x, blocks))
    return s.diag(*((common * s.eye(2) - h * (b.trace() * s.eye(2) - b)) / value
                    for b in blocks))


def choi(size, channel):
    rows = [s.Matrix.hstack(*(channel(s.eye(size)[:, i] * s.eye(size)[:, j].T)
                              for j in range(size))) for i in range(size)]
    return s.Matrix.vstack(*rows)


def zero(matrix):
    return matrix.applyfunc(s.cancel).is_zero_matrix


for channel in (first, second):
    assert zero(channel(s.eye(4)) - s.eye(4))

omega = s.eye(4).vec()
witness = s.diag(*[xi / (3-xi) for xi in x for _ in range(2)]).vec()
matrix = choi(4, first)
assert zero(matrix * witness - omega)
defect = 2*k*(2+k)/(1-k) - 3*h*(1-h)/(1+h)
assert s.cancel(omega.dot(witness) - value - defect) == 0
for j in range(2):
    for i in range(2):
        embedding = s.eye(4)[:, 2*j:2*j+2]
        projection = s.eye(4)[:, 2*i:2*i+2].T
        transition = choi(2, lambda a: projection * second(embedding * a * embedding.T) * projection.T)
        u = s.eye(2).vec()
        assert zero(value * transition - (x[j] - h*int(i == j))*s.eye(4) - h*int(i == j)*u*u.T)
        if i == j:
            assert zero(value * transition * u - (x[j]+h)*u)

point = {h: s.Rational(1, 2), k: (s.sqrt(97)-9)/8}
assert s.cancel(defect.subs(point)) == 0
for channel, dim in ((first, 2), (second, 1)):
    columns = []
    for i in range(4):
        for j in range(4):
            if channel == second and i//2 != j//2:
                continue
            unit = s.eye(4)[:, i] * s.eye(4)[:, j].T
            columns.append((channel(unit)-unit).vec().subs(point))
    assert len(columns)-s.Matrix.hstack(*columns).rank() == dim
print("symbolic unitality and Choi identities passed, h=1/2 fixed dimensions 2,1")
