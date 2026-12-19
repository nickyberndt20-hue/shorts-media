import numpy as np, moderngl, math

# ---------------- math ----------------
def perspective(fovy, aspect, n, f):
    t = 1/math.tan(math.radians(fovy)/2)
    m = np.zeros((4,4), 'f4')
    m[0,0] = t/aspect; m[1,1] = t; m[2,2] = (f+n)/(n-f); m[2,3] = 2*f*n/(n-f); m[3,2] = -1
    return m
def ortho(l, r, b, t, n, f):
    m = np.eye(4, dtype='f4')
    m[0,0] = 2/(r-l); m[1,1] = 2/(t-b); m[2,2] = -2/(f-n)
    m[0,3] = -(r+l)/(r-l); m[1,3] = -(t+b)/(t-b); m[2,3] = -(f+n)/(f-n)
    return m
def lookat(eye, tgt, up=(0,1,0)):
    eye = np.array(eye, 'f4'); tgt = np.array(tgt, 'f4'); up = np.array(up, 'f4')
    f = tgt-eye; f /= np.linalg.norm(f)
    s = np.cross(f, up); s /= np.linalg.norm(s); u = np.cross(s, f)
    m = np.eye(4, dtype='f4'); m[0,:3] = s; m[1,:3] = u; m[2,:3] = -f
    m[:3,3] = -m[:3,:3] @ eye
    return m
def T(x, y, z):
    m = np.eye(4, dtype='f4'); m[:3,3] = (x, y, z); return m
def S(x, y=None, z=None):
    if y is None: y = z = x
    return np.diag([x, y, z, 1]).astype('f4')
def R(axis, ang):
    a = np.array(axis, float); a /= np.linalg.norm(a); c, s = math.cos(ang), math.sin(ang)
    x, y, z = a
    m = np.eye(4, dtype='f4')
    m[:3,:3] = [[c+x*x*(1-c), x*y*(1-c)-z*s, x*z*(1-c)+y*s],
                [y*x*(1-c)+z*s, c+y*y*(1-c), y*z*(1-c)-x*s],
                [z*x*(1-c)-y*s, z*y*(1-c)+x*s, c+z*z*(1-c)]]
    return m
def M(*ms):
    r = np.eye(4, dtype='f4')
    for m in ms: r = r @ m
    return r

# ---------------- LOW-POLY PS3 LOOK (owner request 2026-12-14, PIPELINE.md 2j) ----------------
# True = every mesh is built with few segments + flat-shaded facets, PS3-era lighting (hard key light, rim light, shine)
# and a post grade (bloom, punchy contrast, warm highlights / teal shadows, light grain). False = the old smooth look.
LOWPOLY = True
LP_ROUND, LP_RING, LP_TUBE = 7, 10, 6      # segments for spheres (rings / around), cylinders + cones, tubes
def _lp(n, cap): return min(n, cap) if LOWPOLY else n
# ---------------- meshes (pos, normal) ----------------
def _sp(x, e): return np.sign(x)*np.abs(x)**e
def superellipsoid(e1=0.3, e2=0.3, nu=40, nv=64):
    nu = _lp(nu, LP_ROUND if e1 > 0.6 else 6); nv = _lp(nv, LP_RING if e2 > 0.6 else 12)
    us = np.linspace(-np.pi/2, np.pi/2, nu+1); vs = np.linspace(-np.pi, np.pi, nv+1)
    U, V = np.meshgrid(us, vs, indexing='ij')
    cu, su, cv, sv = np.cos(U), np.sin(U), np.cos(V), np.sin(V)
    P = np.stack([_sp(cu,e1)*_sp(cv,e2), _sp(su,e1), _sp(cu,e1)*_sp(sv,e2)], -1)
    N = np.stack([_sp(cu,2-e1)*_sp(cv,2-e2), _sp(su,2-e1), _sp(cu,2-e1)*_sp(sv,2-e2)], -1)
    N /= np.linalg.norm(N, axis=-1, keepdims=True)+1e-9
    return grid_tris(P, N)
def grid_tris(P, N, flip=False):
    a = P[:-1,:-1]; b = P[1:,:-1]; c = P[1:,1:]; d = P[:-1,1:]
    na = N[:-1,:-1]; nb = N[1:,:-1]; nc = N[1:,1:]; nd = N[:-1,1:]
    if flip:
        tri = [a, c, b, a, d, c]; trn = [na, nc, nb, na, nd, nc]
    else:
        tri = [a, b, c, a, c, d]; trn = [na, nb, nc, na, nc, nd]
    p = np.stack(tri, 2).reshape(-1, 3); n = np.stack(trn, 2).reshape(-1, 3)
    return np.hstack([p, n]).astype('f4')
def box():
    F = []
    for ax in range(3):
        for sgn in (-1, 1):
            n = np.zeros(3); n[ax] = sgn
            u = np.zeros(3); u[(ax+1)%3] = 1; v = np.zeros(3); v[(ax+2)%3] = 1
            c = n*0.5
            q = [c-u/2-v/2, c+u/2-v/2, c+u/2+v/2, c-u/2+v/2]
            if sgn < 0: q = q[::-1]
            for i in (0,1,2,0,2,3): F.append(np.r_[q[i], n])
    return np.array(F, 'f4')
def box_open_top():  # unit box y in [0,1], x,z in [-.5,.5], no top
    b = box(); keep = []
    for i in range(0, len(b), 6):
        if b[i,4] > 0.5: continue
        keep.append(b[i:i+6])
    b = np.vstack(keep); b[:,1] += 0.5; return b
def cylinder(n=48, caps=True):
    n = _lp(n, LP_RING)
    a = np.linspace(0, 2*np.pi, n+1)
    V = []
    for i in range(n):
        a0, a1 = a[i], a[i+1]
        p = lambda ang, y: [math.cos(ang), y, math.sin(ang)]
        n0 = [math.cos(a0), 0, math.sin(a0)]; n1 = [math.cos(a1), 0, math.sin(a1)]
        for (pp, nn) in [(p(a0,0),n0),(p(a1,1),n1),(p(a1,0),n1),(p(a0,0),n0),(p(a0,1),n0),(p(a1,1),n1)]:
            V.append(pp+nn)
        if caps:
            for (pp) in [[0,1,0], p(a1,1), p(a0,1)]: V.append(pp+[0,1,0])
            for (pp) in [[0,0,0], p(a0,0), p(a1,0)]: V.append(pp+[0,-1,0])
    return np.array(V, 'f4')
def sphere(nu=24, nv=36): return superellipsoid(1, 1, nu, nv)
def cone(n=48):  # apex at y=0, rim radius 1 at y=1 (inverted bowl), normals face inward/up
    n = _lp(n, LP_RING)
    a = np.linspace(0, 2*np.pi, n+1); V = []
    for i in range(n):
        a0, a1 = a[i], a[i+1]
        for ang, y in [(a0,1),(a1,1),(a1,0),(a0,1),(a1,0),(a0,0)]:
            r = y
            nn = np.array([-math.cos(ang), 1.0, -math.sin(ang)]); nn /= np.linalg.norm(nn)
            V.append([r*math.cos(ang), y, r*math.sin(ang), *nn])
    return np.array(V, 'f4')
def tube(path, r, n=20, closed=False):
    n = _lp(n, LP_TUBE)
    path = np.asarray(path, float)
    if LOWPOLY and len(path) > 16 and not closed: path = np.vstack([path[:-1:2], path[-1:]])   # chunkier bends
    m = len(path)
    if closed: path = np.vstack([path, path[:1]]); m += 1
    tang = np.gradient(path, axis=0)
    if closed: tang[0] = tang[-1] = path[1]-path[-2]
    tang /= np.linalg.norm(tang, axis=1, keepdims=True)
    ref = np.array([0, 1, 0.]) if abs(tang[0,1]) < 0.9 else np.array([1, 0, 0.])
    P = np.zeros((m, n+1, 3)); N = np.zeros((m, n+1, 3))
    nrm = np.cross(tang[0], ref); nrm /= np.linalg.norm(nrm)
    for i in range(m):
        t = tang[i]
        nrm = nrm - t*np.dot(nrm, t); nrm /= np.linalg.norm(nrm); b = np.cross(t, nrm)
        for j, a in enumerate(np.linspace(0, 2*np.pi, n+1)):
            d = math.cos(a)*nrm + math.sin(a)*b
            P[i, j] = path[i] + r*d; N[i, j] = d
    return grid_tris(P, N, flip=True)
def icosphere():
    return superellipsoid(1, 1, 6, 8)
def plane_grid(nx, nz):  # unit square x,z in [0,1], y=0, normals up (normals recomputed per frame)
    xs = np.linspace(0, 1, nx+1); zs = np.linspace(0, 1, nz+1)
    X, Z = np.meshgrid(xs, zs, indexing='ij')
    return X, Z

# ---------------- renderer ----------------
VS = """
#version 330
in vec3 in_pos; in vec3 in_nrm;
#ifdef INST
in vec4 i_off; in vec3 i_col;
out vec3 v_icol;
#endif
uniform mat4 u_model; uniform mat3 u_nmat; uniform mat4 u_vp; uniform mat4 u_lvp;
out vec3 v_wp; out vec3 v_n; out vec4 v_ls;
void main(){
  vec4 wp;
#ifdef INST
  wp = vec4(in_pos*i_off.w + i_off.xyz, 1.0); v_n = in_nrm; v_icol = i_col;
#else
  wp = u_model*vec4(in_pos,1.0); v_n = u_nmat*in_nrm;
#endif
  v_wp = wp.xyz; v_ls = u_lvp*wp; gl_Position = u_vp*wp;
}"""
FS = """
#version 330
in vec3 v_wp; in vec3 v_n; in vec4 v_ls;
#ifdef INST
in vec3 v_icol;
#endif
uniform vec3 u_col; uniform float u_alpha; uniform int u_mat; uniform float u_spec; uniform float u_shin;
uniform vec3 u_eye; uniform vec3 u_ldir; uniform sampler2DShadow u_shadow; uniform vec3 u_bg;
uniform float u_emis; uniform float u_fres; uniform vec2 u_fog; uniform int u_flat;
uniform float u_cutx; uniform vec3 u_win; uniform float u_heat; uniform float u_press; uniform float u_frost;
float hsh(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7)))*43758.5453); }
float vnoise(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.0-2.0*f);
  return mix(mix(hsh(i),hsh(i+vec2(1,0)),f.x), mix(hsh(i+vec2(0,1)),hsh(i+vec2(1,1)),f.x), f.y); }
vec3 ramp(float s){
  s = clamp(s,0.0,1.0);
  vec3 c0=vec3(0.15,0.35,0.95), c1=vec3(0.10,0.80,0.90), c2=vec3(0.35,0.90,0.35), c3=vec3(1.0,0.85,0.15), c4=vec3(0.95,0.18,0.12);
  if(s<0.25) return mix(c0,c1,s/0.25); if(s<0.5) return mix(c1,c2,(s-0.25)/0.25);
  if(s<0.75) return mix(c2,c3,(s-0.5)/0.25); return mix(c3,c4,(s-0.75)/0.25);
}
out vec4 f;
float shadow(vec3 n){
  vec3 p = v_ls.xyz/v_ls.w*0.5+0.5;
  if(p.x<0.0||p.x>1.0||p.y<0.0||p.y>1.0) return 1.0;
  float b = 0.0006 + 0.0015*(1.0-abs(dot(n,-u_ldir)));
  float s=0.0; vec2 ts = vec2(1.0/2048.0);
  for(int i=-2;i<=2;i++) for(int j=-2;j<=2;j++) s += texture(u_shadow, vec3(p.xy+vec2(i,j)*ts*1.3, p.z-b));
  return s/25.0;
}
vec3 tiles(vec3 base, vec3 n){
  vec2 uv; float sz = 0.15; vec3 an = abs(n);
  if(an.y>0.7){ uv = v_wp.xz; sz = 0.30; }
  else if(an.z>0.7){ uv = v_wp.xy; if(v_wp.y>1.25) return base*1.02; }
  else { uv = v_wp.zy; if(v_wp.y>1.25) return base*1.02; }
  vec2 g = abs(fract(uv/sz)-0.5)*sz;
  float w = 0.0035; float m = smoothstep(sz*0.5-w-0.0015, sz*0.5-w, max(g.x,g.y));
  vec2 id = floor(uv/sz); float r = fract(sin(dot(id, vec2(12.9898,78.233)))*43758.5453);
  vec3 t = base*(0.97+0.05*r);
  return mix(t, base*0.78, m);
}
void main(){
  if(v_wp.x > u_cutx) discard;
  vec3 n = normalize(v_n);
  vec3 v = normalize(u_eye - v_wp);
  if(u_flat==1){ vec3 fn = normalize(cross(dFdx(v_wp), dFdy(v_wp))); if(dot(fn, n) < 0.0) fn = -fn; n = fn; }   // faceted low-poly
  if(u_mat==4){ vec3 dir=normalize(v_wp-u_eye); float h=clamp(dir.y*1.4+0.25,0.0,1.0);
    vec3 sk = mix(vec3(0.86,0.91,0.97), vec3(0.36,0.60,0.92), h); f = vec4(pow(sk,vec3(1.0/1.15)),1.0); return; }
  if(!gl_FrontFacing) n = -n;
  vec3 col = u_col;
#ifdef INST
  col = v_icol;
#endif
  if(u_mat==1) col = tiles(col, n);
  if(u_mat==6){
    vec3 an = abs(n); vec2 uv;
    if(an.y > 0.7){ col = vec3(0.55,0.57,0.6); }
    else {
      uv = (an.z > an.x) ? v_wp.xy : v_wp.zy;
      vec2 sz = vec2(1.6, 2.0);
      vec2 gg = abs(fract(uv/sz)-0.5)*sz;
      float fr = step(sz.x*0.5-0.16, gg.x) + step(sz.y*0.5-0.22, gg.y);
      vec2 id = floor(uv/sz); float rr = fract(sin(dot(id, vec2(12.9898,78.233)))*43758.5453);
      vec3 glass = mix(vec3(0.20,0.33,0.50), vec3(0.55,0.70,0.85), clamp(v_wp.y/60.0,0.0,1.0)*0.6 + 0.25*rr);
      if(rr > 0.93) glass = vec3(1.0,0.88,0.6)*0.9;
      col = mix(glass, col, clamp(fr,0.0,1.0));
    }
  }
  if(u_mat==5){ float g1 = vnoise(v_wp.xz*55.0), g2 = vnoise(v_wp.xz*140.0+7.0); col *= 0.62 + 0.55*g1*g2 + 0.25*g2; }
  float extraA = 0.0;
  if(u_mat==2){
    vec2 q = abs(v_wp.xy)/u_win.xy;
    float F = pow(pow(q.x,u_win.z)+pow(q.y,u_win.z), 1.0/u_win.z);
    if(F < 1.0) discard;
    float d = (F-1.0);
    float w = clamp((u_win.z-3.0)/6.0, 0.0, 1.0);
    float ratio = min(q.x,q.y)/max(max(q.x,q.y),1e-4);
    float corner = pow(ratio, 4.0)*exp(-d*9.0);
    float stv = (0.12 + 0.42*exp(-d*4.0) + w*1.3*corner) * u_press;
    col = mix(col, ramp(stv), u_heat);
  }
  if(u_mat==3){
    float nz = vnoise(v_wp.xy*90.0)*0.6 + vnoise(v_wp.xy*260.0)*0.4;
    vec2 q = v_wp.xy/vec2(0.12,0.17);
    float edge = clamp(length(q)*0.9, 0.0, 1.0);
    float fr2 = clamp(u_frost*(0.55+0.6*nz)*(0.6+0.6*edge), 0.0, 1.0);
    col = mix(col, vec3(0.97,0.98,1.0), fr2); extraA = fr2*0.75;
  }
  float sh = shadow(n);
  vec3 L = -u_ldir;
  float diff = max(dot(n,L),0.0);
  float hemi = 0.5+0.5*n.y;
  vec3 amb = mix(vec3(0.50,0.49,0.48), vec3(0.68,0.70,0.73), hemi);
  vec3 h = normalize(L+v);
  float sp = pow(max(dot(n,h),0.0), u_shin)*u_spec;
  vec3 c = col*(amb + vec3(1.0,0.98,0.95)*0.50*diff*sh) + sp*sh*vec3(1.0);
  if(u_flat==1){   // PS3-era lighting: darker cool ambient, hard warm key, glossy shine, rim light
    amb = mix(vec3(0.30,0.33,0.40), vec3(0.50,0.55,0.62), hemi);
    float sp3 = pow(max(dot(n,h),0.0), max(u_shin, 24.0))*(u_spec*1.1 + 0.05);
    float rim = pow(1.0-max(dot(n,v),0.0), 2.5)*0.35*(0.4+0.6*hemi);
    c = col*(amb + vec3(1.0,0.93,0.80)*0.75*diff*sh) + sp3*sh*vec3(1.0,0.97,0.9) + rim*vec3(0.75,0.85,1.0);
  }
  c = mix(c, col, u_emis);
  float fr = pow(1.0-max(dot(n,v),0.0), 3.0);
  float a = clamp(u_alpha + extraA, 0.0, 1.0);
  if(u_fres>0.0){ a = clamp(u_alpha + fr*u_fres, 0.0, 1.0); c += fr*0.25*u_fres; }
  float d = length(v_wp-u_eye);
  float fg = smoothstep(u_fog.x, u_fog.y, d);
  c = mix(c, u_bg, fg*0.85);
  if(u_mat==2 || u_mat==3) c = mix(c, col, u_mat==2 ? u_heat*0.55 : 0.0);
  f = vec4(pow(clamp(c,0.0,1.0), vec3(1.0/1.15)), a);
}"""
SVS = """
#version 330
in vec3 in_pos;
#ifdef INST
in vec4 i_off;
#endif
uniform mat4 u_model; uniform mat4 u_lvp;
void main(){
#ifdef INST
 gl_Position = u_lvp*vec4(in_pos*i_off.w+i_off.xyz,1.0);
#else
 gl_Position = u_lvp*u_model*vec4(in_pos,1.0);
#endif
}"""
SFS = "#version 330\nvoid main(){}"

class Renderer:
    def __init__(s, W, H, ss=1):
        s.W, s.H = W, H
        s.ctx = moderngl.create_standalone_context(backend='egl')
        c = s.ctx
        s.prog = c.program(vertex_shader=VS, fragment_shader=FS)
        s.iprog = c.program(vertex_shader=VS.replace("#version 330", "#version 330\n#define INST"),
                            fragment_shader=FS.replace("#version 330", "#version 330\n#define INST"))
        s.sprog = c.program(vertex_shader=SVS, fragment_shader=SFS)
        s.siprog = c.program(vertex_shader=SVS.replace("#version 330", "#version 330\n#define INST"), fragment_shader=SFS)
        s.stex = c.depth_texture((2048, 2048)); s.stex.compare_func = '<='; s.stex.repeat_x = s.stex.repeat_y = False
        s.stex.filter = (moderngl.LINEAR, moderngl.LINEAR)
        s.sfbo = c.framebuffer(depth_attachment=s.stex)
        s.msfbo = c.framebuffer(color_attachments=[c.renderbuffer((W, H), 4, samples=4)],
                                depth_attachment=c.depth_renderbuffer((W, H), samples=4))
        s.fbo = c.framebuffer(color_attachments=[c.renderbuffer((W, H), 4)])
        s.cache = {}
        s.inst_buf = c.buffer(reserve=7*4*20000)
    def mesh(s, key, data):
        if key in s.cache and data is None: return s.cache[key]
        if key in s.cache:
            m = s.cache[key]
            if m['n'] == len(data): m['vbo'].write(data.tobytes()); return m
            m['vbo'].release()
        vbo = s.ctx.buffer(data.tobytes())
        m = dict(n=len(data), vbo=vbo,
                 vao=s.ctx.vertex_array(s.prog, [(vbo, '3f 3f', 'in_pos', 'in_nrm')]),
                 svao=s.ctx.vertex_array(s.sprog, [(vbo, '3f 12x', 'in_pos')]),
                 ivao=s.ctx.vertex_array(s.iprog, [(vbo, '3f 3f', 'in_pos', 'in_nrm'), (s.inst_buf, '4f 3f/i', 'i_off', 'i_col')]),
                 sivao=s.ctx.vertex_array(s.siprog, [(vbo, '3f 12x', 'in_pos'), (s.inst_buf, '4f 12x/i', 'i_off')]))
        s.cache[key] = m; return m
    def render(s, items, eye, tgt, fov, bg, ldir, particles=None, fog=(2.5, 7.0), roll=0.0, shadow=((0, 0.6, 0.4), 1.6)):
        c = s.ctx
        V = lookat(eye, tgt, (math.sin(roll), math.cos(roll), 0)); P = perspective(fov, s.W/s.H, 0.05, 700)
        VP = (P @ V).astype('f4')
        ldir = np.array(ldir, 'f4'); ldir /= np.linalg.norm(ldir)
        sc_, ex_ = np.array(shadow[0], 'f4'), shadow[1]
        LV = lookat(sc_ - ldir*ex_*3, sc_); LP = ortho(-ex_, ex_, -ex_, ex_, 0.1, ex_*6)
        LVP = (LP @ LV).astype('f4')
        s.VP = VP
        # shadow pass
        s.sfbo.use(); c.viewport = (0, 0, 2048, 2048); s.sfbo.clear(depth=1.0)
        c.enable(moderngl.DEPTH_TEST); c.disable(moderngl.BLEND); c.disable(moderngl.CULL_FACE)
        s.sprog['u_lvp'].write(LVP.T.tobytes())
        for it in items:
            if it.get('alpha', 1) < 1 or it.get('noshadow'): continue
            s.sprog['u_model'].write(it['model'].T.astype('f4').tobytes()); it['mesh']['svao'].render()
        if particles is not None and len(particles):
            s.inst_buf.write(particles.astype('f4').tobytes())
        # main
        s.msfbo.use(); c.viewport = (0, 0, s.W, s.H)
        s.msfbo.clear(*bg, 1.0, depth=1.0)
        s.stex.use(0)
        for p in (s.prog, s.iprog):
            p['u_vp'].write(VP.T.tobytes()); p['u_lvp'].write(LVP.T.tobytes()); p['u_eye'].value = tuple(eye)
            p['u_ldir'].value = tuple(ldir); p['u_shadow'].value = 0; p['u_bg'].value = tuple(bg); p['u_fog'].value = fog
            p['u_flat'].value = 1 if LOWPOLY else 0
        def draw(it, prog=None):
            p = s.prog
            m = it['model'].astype('f4')
            p['u_model'].write(m.T.tobytes())
            nm = np.linalg.inv(m[:3,:3]).T.astype('f4'); p['u_nmat'].write(nm.T.tobytes())
            p['u_col'].value = tuple(it['col']); p['u_alpha'].value = it.get('alpha', 1.0)
            p['u_mat'].value = it.get('mat', 0); p['u_spec'].value = it.get('spec', 0.15); p['u_shin'].value = it.get('shin', 40.0)
            p['u_emis'].value = it.get('emis', 0.0); p['u_fres'].value = it.get('fres', 0.0)
            p['u_cutx'].value = it.get('cutx', 99.0); p['u_win'].value = tuple(it.get('win', (0.12, 0.17, 2.0)))
            p['u_heat'].value = it.get('heat', 0.0); p['u_press'].value = it.get('press', 1.0); p['u_frost'].value = it.get('frost', 0.0)
            it['mesh']['vao'].render()
        c.disable(moderngl.BLEND)
        for it in items:
            if it.get('alpha', 1) >= 1: draw(it)
        if particles is not None and len(particles):
            p = s.iprog
            p['u_alpha'].value = 1.0; p['u_mat'].value = 0; p['u_spec'].value = 0.6; p['u_shin'].value = 60.0
            p['u_emis'].value = 0.08; p['u_fres'].value = 0.0; p['u_cutx'].value = 99.0
            s.cache['ico']['ivao'].render(instances=len(particles))
        tr = [it for it in items if it.get('alpha', 1) < 1 and it.get('alpha', 1) > 0.003]
        tr.sort(key=lambda it: (it.get('order', 0), -np.linalg.norm(np.array(it.get('center', it['model'][:3,3])) - eye)))
        c.enable(moderngl.BLEND); c.blend_func = moderngl.SRC_ALPHA, moderngl.ONE_MINUS_SRC_ALPHA
        s.msfbo.depth_mask = False
        c.enable(moderngl.CULL_FACE)
        for it in tr:
            c.cull_face = 'front'; draw(it)
            c.cull_face = 'back'; draw(it)
        c.disable(moderngl.CULL_FACE); s.msfbo.depth_mask = True
        c.copy_framebuffer(s.fbo, s.msfbo)
        img = np.frombuffer(s.fbo.read(components=3), np.uint8).reshape(s.H, s.W, 3)[::-1]
        return ps3_grade(img) if LOWPOLY else img
    def project(s, p):
        v = s.VP @ np.array([*p, 1.0])
        if v[3] <= 0: return None
        n = v[:3]/v[3]
        return ((n[0]*0.5+0.5)*s.W, (1-(n[1]*0.5+0.5))*s.H)


# ---------------- PS3 post grade (uint8 + OpenCV, cheap per frame) ----------------
import cv2
def _grade_lut():
    x = np.arange(256)/255.0
    s_ = 1/(1+np.exp(-(x-0.5)*7.0)); s_ = (s_-s_[0])/(s_[-1]-s_[0])                 # S-curve (punchy contrast)
    y = (0.55*s_ + 0.45*x)**1.12
    r = np.clip(y*1.04 + 0.01, 0, 1); g = np.clip(y*1.00, 0, 1); b = np.clip(y*0.93 + 0.05*(1-x), 0, 1)   # warm highs, teal-ish lows
    return np.stack([(c*255).astype(np.uint8) for c in (r, g, b)], -1).reshape(256, 1, 3)
_LUT = _grade_lut()
_GRAIN = None
def ps3_grade(img):
    global _GRAIN
    h, w = img.shape[:2]
    im = cv2.LUT(np.ascontiguousarray(img), _LUT)
    # slight desaturation (PS3 games were rarely fully saturated)
    grey = cv2.cvtColor(cv2.cvtColor(im, cv2.COLOR_RGB2GRAY), cv2.COLOR_GRAY2RGB)
    im = cv2.addWeighted(im, 0.85, grey, 0.15, 0)
    # bloom: bright parts, blurred at quarter size, added back
    q = cv2.resize(im, (w//4, h//4), interpolation=cv2.INTER_AREA)
    br = cv2.subtract(q, (205, 205, 205, 0))
    br = cv2.GaussianBlur(br, (0, 0), 12)
    br = cv2.resize(br, (w, h), interpolation=cv2.INTER_LINEAR)
    im = cv2.add(im, cv2.multiply(br, (1.6, 1.6, 1.6, 0)))
    # light static grain (same pattern rolled each frame -> cheap)
    if _GRAIN is None or _GRAIN.shape[:2] != (h, w):
        _GRAIN = (np.random.default_rng(5).normal(0, 5, (h, w, 1)) + 128).clip(0, 255).astype(np.uint8).repeat(3, 2)
    gr = np.roll(_GRAIN, (np.random.randint(0, h), np.random.randint(0, w)), (0, 1))
    im = cv2.addWeighted(im, 1.0, gr, 0.35, -128*0.35)
    return im
