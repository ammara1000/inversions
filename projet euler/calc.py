from math import *
def invert(pole, rapport, point):# -> (#type :float, #type: float)
    distance_point_pole = distance(pole, point)
    if distance_point_pole == 0:
        return pole
    vecteur = vectoradd(point, vectormultiply(pole, -1))
    distance_pole_image = rapport**2/distance_point_pole
    return vectoradd(vectormultiply(vecteur, distance_pole_image/distance_point_pole), pole)


def vectormultiply(vector, mult):# -> (#type: float, #type: float)
    return (vector[0] * mult, vector[1] * mult)


def vectoradd(vector1, vector2):
    return (vector1[0]+vector2[0], vector1[1]+vector2[1])

def axialsymetry(point,dir1,dir2):
    vectorbase = vectoradd(dir2, vectormultiply(dir1, -1))
    vectorproj = vectoradd(point, vectormultiply(dir1, -1))
    middle = vectoradd(dir1, vectormultiply(vectorbase, scalarproduct(vectorbase, vectorproj)/(norm(vectorbase) **2)))
    normalvector = vectoradd(point, vectormultiply(middle, -1))
    return vectoradd(vectormultiply(normalvector, -1),middle)

def scalarproduct(vector1, vector2):
    return vector1[0] * vector2[0] + (vector1[1] * vector2[1])

def norm(vector):
    return sqrt(vector[0]**2 + (vector[1]**2))

def distance(v1, v2):
    return sqrt(((v1[0] - v2[0])**2) + ((v1[1] - v2[1])**2))

def oskar1(point, center, dir1, dir2):
    v1 = vectoradd(point, vectormultiply(center, -1))
    v2 = vectoradd(dir1, vectormultiply(dir2, -1))
    intersection = realsystemsolve(point, v1, dir1, v2)
    return invert(center, distance(intersection, center), point)

def oskar3(point, center, dir1, dir2):
    v1 = vectoradd(point, vectormultiply(center, -1))
    v2 = vectoradd(dir1, vectormultiply(dir2, -1))
    intersection = fakesystemsolve1(point, v1, dir1, v2)
    return invert(center, distance(intersection, center), point)


def realsystemsolve(point1, vec1, point2, vec2):
    a1, b1 = -vec1[1], vec1[0]
    a2, b2 = -vec2[1], vec2[0]
    c1 = a1 * point1[0] + (b1 * point1[1])
    c2 = a2 * point2[0] + (b2 * point2[1])
    d = det([[a1, b1],[a2, b2]])
    dx = det([[c1, b1],[c2, b2]])
    dy = det([[a1, c1],[a2, c2]])
    if d == 0:
        return (0, 0)
    return (dx/d, dy/d)

def fakesystemsolve1(point1, vec1, point2, vec2):
    a1, b1 = -vec1[1], vec1[0]
    a2, b2 = -vec2[1], vec2[0]
    c1 = a1 * point1[0] + (b1 * point1[1])
    c2 = a2 * point2[0] + (b2 * point2[1])
    d = det([[a1, b1],[a2, b2]])
    dx = det([[c1, b1],[c2, b2]])
    dy = det([[a1, c2],[a2, c2]])
    if d == 0:
        return (0, 0)
    return (dx/d, dy/d)




def det(mat):
    return mat[0][0] * mat[1][1] - (mat[0][1] * mat[1][0])
    

def rotation(point, center, angle):
    point = vectoradd(point, vectormultiply(center, -1))
    point = (point[0] * cos(angle) - (point[1] * sin(angle)), point[0] * sin(angle) + (point[1] * cos(angle)))
    return vectoradd(point, center)

def homotethy(point, center, rapport):
    return vectoradd(center, vectormultiply(vectoradd(point, vectormultiply(center, -1)), rapport))

def baptiste1(point, center, axehorz, axevert):
    tpoint = vectoradd(point, vectormultiply(center, -1))
    nvec = (-tpoint[1], tpoint[0])
    if nvec[0] == 0 and nvec[1] == 0:
        return center
    intersect = ellint(nvec, axehorz, axevert)
    if distance(tpoint, intersect[0]) > distance(tpoint, intersect[1]):
        return invert(center, norm(intersect[1]), point)
    else:
        return invert(center, norm(intersect[0]), point)
    

def ellint(nvec, axehorz, axevert):
    if nvec[0] == 0:
        return [(axehorz/2, 0), (-axehorz/2, 0)]
    n1 = nvec[0]
    n2 = nvec[1]
    h = axehorz
    v = axevert
    result = (h * n1 * v)/sqrt(n2 **2 * v **2 + (h **2 * n1 **2))
    return [(-n2 * result/n1, result), (n2 * result/n1, -result)]
    


def mid(p1, p2):
    return ((p1[0] + p2[0])/2, (p1[1] + p2[1])/2)

def distpd(point, dir1, dir2):
    vec = vectoradd(dir2, vectormultiply(dir1, -1))
    vecn = (-vec[1], vec[0])
    vecp = vectoradd(point, vectormultiply(dir1, -1))
    return norm(vectormultiply(vecn, scalarproduct(vecp, vecn)/(norm(vecn)**2)))

def spiral(angle, rapport):
    return (rapport * angle * cos(angle), rapport * angle * sin(angle))

def baptiste2(point, center, rapport):
    tpoint = vectoradd(point, vectormultiply(center, -1))
    if norm(tpoint) == 0:
        return center
    tpoint = vectormultiply(tpoint, 1/norm(tpoint))
    r = norm(spiral(anglevec(tpoint), rapport))
    return invert(center, r, point)

def anglevec(normalvector):
    if not norm(normalvector) == 1:
        return 0
    if normalvector[1] >= 0:
        return asin(normalvector[0])
    if normalvector[1] < 0:
        return 2 * pi - asin(normalvector[0])
    
def circlesymetry(point, center, ray):
    vec = vectoradd(point, vectormultiply(center, -1))
    if norm(vec) == 0:
        return center
    nvec = (-vec[1], vec[0])
    rvec = vectormultiply(vec, ray/norm(vec))
    middle = vectoradd(center, rvec)
    return axialsymetry(point, middle, vectoradd(middle, nvec))

def oskar2(point, summet, a):
    tpoint = vectoradd(point, vectormultiply(summet, -1))
    f = (0, 1/(4*a))
    vec = vectoradd(tpoint, vectormultiply(f, -1))
    if vec == 0:
        return vectoradd(summet, f)
    nvec = (-vec[1], vec[0])
    c = nvec[0] * f[0] + (nvec[1] * f[1])
    disc = nvec[0] ** 2 + (4 * nvec[1] * c)
    if disc < 0:
        return vectoradd(summet, f)
    r1 = (-nvec[0] + sqrt(disc))/(2 * nvec[1])
    r2 = (-nvec[0] - sqrt(disc))/(2 * nvec[1])
    if distance(tpoint, (r1, r1 ** 2)) > distance(tpoint, (r2, r2 ** 2)):
        return invert(vectoradd(summet, f), distance(f, (r2, r2 **2)), point)
    else:
        return invert(vectoradd(summet, f), distance(f, (r1, r1 **2)), point)
    
def plis(tab, dir1, dir2, dir3, dir4):
    mat=[]
    overwrite=[]
    for x in range(len(tab)):
        sub_overwrite=[]
        sub_mat=[]
        for y in range(len(tab[x])):
            sub_overwrite.append((255, 255, 255))
            sub_mat.append((x,y))
        overwrite.append(sub_overwrite)
        mat.append(sub_mat)
    for x in range(len(mat)):
        for y in range(len(mat[x])):
            #print(sameside((x, y), dir1, dir2, dir3))
            if sameside((x, y), dir1, dir2, dir3):
                #old=mat[x][y]
                mat[x][y] = axialsymetry((x, y), dir1, dir2)
                #print(old==mat[x][y])
            #else:
            #    mat[x][y] = (x, y)
    dir3_ = axialsymetry(dir3, dir1, dir2)
    dir4_ = axialsymetry(dir4, dir1, dir2)
    for x in range(len(mat)):
        for y in range(len(mat[x])):
            if not sameside(mat[x][y], dir3_, dir4_, dir1):
                mat[x][y] = axialsymetry(mat[x][y], dir3_, dir4_)
    for x in range(len(mat)):
        for y in range(len(mat[x])):
            if not sameside((x, y), dir1, dir2, dir3):
                try:
                    overwrite[x][y] = tab[x][y]
                except IndexError:
                    pass
    for x in range(len(mat)):
        for y in range(len(mat[x])):
            if sameside((x, y), dir2, dir1, dir3) and sameside((x, y), dir3, dir4, dir1):
                try:
                    overwrite[int(mat[x][y][0])][int(mat[x][y][1])] = tab[x][y]
                except IndexError:
                    pass
    for x in range(len(mat)):
        for y in range(len(mat[x])):
            if not sameside((x, y), dir3, dir4, dir1):
                try:
                    overwrite[int(mat[x][y][0])][int(mat[x][y][1])] = tab[x][y]
                except IndexError:
                    pass
    #print(mat)
    return overwrite
    


"""def sameside(point, dir1, dir2, otherpoint):
    vecdir = vectoradd(dir2, vectormultiply(dir2, -1))
    nvec = (-vecdir[1], vecdir[0])
    c = dir1[0] * nvec[0] + (dir1[1] * nvec[1])
    s1 = otherpoint[0] * nvec[0] + (otherpoint[1] * nvec[1]) - c
    s2 = point[0] * nvec[0] + (point[1] * nvec[1]) - c
    if sign(s1) == sign(s2):
        return True
    else:
        return False"""
def sameside(point, dir1, dir2, otherpoint):
    cross=realsystemsolve(point, vectoradd(otherpoint, vectormultiply(point, -1)), dir1, vectoradd(dir2, vectormultiply(dir1, -1)))
    distance1=distance(cross,point)
    distance2=distance(cross,otherpoint)
    return not abs(distance1+distance2 - distance(point,otherpoint)) < 1
def sign(num):
    if num < 0:
        return -1
    elif num == 0:
        return 0
    else:
        return 1


def drapeau(tab, rapport):
    mat = tab.clone()
    for (x, y) in mat:
        mat[x][y] = (255, 255, 255)
    for (x, y) in tab:
        s = sin(x) * rapport
        try:
            mat[x][round(y + s)] = tab[x][y]
        except IndexError:
            pass
    return mat