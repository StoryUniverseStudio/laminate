"""Rebuilds Laminate.blend. Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py

The materials use no pictures. The wood print is cut from an imaginary log, whose growth rings make the grain. Change the settings in LOOKS. Don't edit the .blend file by hand.
"""
import bpy, os
NAME = 'Laminate'
#        name: colour, print colour, wood print, speckle, shine
LOOKS = {'Light oak laminate': ((.500, .305, .150), (.330, .178, .076), 1., 0., .40),
         'Brown oak laminate': ((.180, .088, .040), (.085, .038, .017), 1., 0., .40),
         'Maple laminate': ((.620, .430, .245), (.500, .310, .150), .55, 0., .40),
         'White laminate': ((.700, .690, .660), (.5, .5, .5), 0., 0., .45),
         'Grey laminate': ((.330, .330, .325), (.150, .150, .150), 0., .7, .40),
         'Black laminate': ((.020, .020, .021), (.05, .05, .05), 0., 0., .40),
         'Light oak edging': ((.440, .255, .115), (.330, .178, .076), .35, 0., .55),
         'Brown edging': ((.095, .046, .022), (.05, .02, .01), .2, 0., .55),
         'Black edging': ((.016, .016, .017), (.05, .05, .05), 0., 0., .55)}
ATTRIBUTES = ('wear', 'cavity', 'grime', 'damp')
SETTINGS = (('Colour', 'Color', (.5, .305, .15, 1)), ('Print colour', 'Color', (.33, .178, .076, 1)), ('Wood print', 'Float', 1.), ('Speckle', 'Float', 0.), ('Shine', 'Float', .4), ('Scuffs', 'Float', .35), ('Stains', 'Float', .25), ('Ink marks', 'Float', .15))


class Shade:   # short names for shader nodes
    def __init__(self, t): self.t, self.n = t, 0
    def N(self, kind, **k):
        n = self.t.nodes.new(kind); n.location = ((self.n % 14) * 190, -(self.n // 14) * 330); self.n += 1; [setattr(n, a, b) for a, b in k.items()]; return n
    def put(self, v, s): self.t.links.new(v, s) if hasattr(v, 'links') else setattr(s, 'default_value', v)
    def m(self, op, *a, clamp=False):
        n = self.N('ShaderNodeMath', operation=op, use_clamp=clamp); [self.put(v, n.inputs[i]) for i, v in enumerate(a)]; return n.outputs[0]
    def add(self, *a): return a[0] if len(a) == 1 else self.m('ADD', a[0], self.add(*a[1:]))
    def mul(self, *a): return a[0] if len(a) == 1 else self.m('MULTIPLY', a[0], self.mul(*a[1:]))
    def cl(self, v): return self.m('ADD', v, 0., clamp=True)
    def ramp(self, v, a, b, lo=0., hi=1.): n = self.N('ShaderNodeMapRange', interpolation_type='SMOOTHSTEP'); [self.put(x, n.inputs[i]) for i, x in enumerate((v, a, b, lo, hi))]; return n.outputs[0]
    def at(self, p, scale): n = self.N('ShaderNodeVectorMath', operation='MULTIPLY'); self.put(p, n.inputs[0]); n.inputs[1].default_value = scale if isinstance(scale, tuple) else (scale,) * 3; return n.outputs[0]
    def noise(self, p, scale, detail=3., rough=.55): n = self.N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.; n.inputs['Detail'].default_value = detail; n.inputs['Roughness'].default_value = rough; self.put(self.at(p, scale), n.inputs['Vector']); return n.outputs[0]
    def cells(self, p, scale, feature='F1'): n = self.N('ShaderNodeTexVoronoi', feature=feature); n.inputs['Scale'].default_value = 1.; self.put(self.at(p, scale), n.inputs['Vector']); return n
    def mix(self, f, a, b, kind='MIX'):
        n = self.N('ShaderNodeMix', data_type='RGBA', blend_type=kind); self.put(f, n.inputs[0]); c = [s for s in n.inputs if s.type == 'RGBA']; [self.put(v if hasattr(v, 'links') else (*v, 1.), s) for v, s in zip((a, b), c)]; return next(o for o in n.outputs if o.type == 'RGBA')


def group():
    g = bpy.data.node_groups.new(NAME, 'ShaderNodeTree'); I = g.interface
    for n, t, d in SETTINGS:
        s = I.new_socket(n, in_out='INPUT', socket_type='NodeSocket' + t); s.default_value = d
        if t == 'Float': s.min_value, s.max_value, s.subtype = 0., 1., 'FACTOR'
    for n, t in (('Colour', 'Color'), ('Roughness', 'Float'), ('Normal', 'Vector')): I.new_socket(n, in_out='OUTPUT', socket_type='NodeSocket' + t)
    q = Shade(g); gi = q.N('NodeGroupInput').outputs; out = q.N('NodeGroupOutput'); at = {a: q.N('ShaderNodeAttribute', attribute_name=a).outputs['Fac'] for a in ATTRIBUTES}
    uv = q.N('ShaderNodeUVMap', uv_map='UVMap').outputs[0]; ob = q.N('ShaderNodeObjectInfo').outputs['Random']; pick = lambda k: q.m('FRACT', q.mul(ob, k)); part = lambda a, b: q.mul(q.add(a, -.5), b)
    x = q.N('ShaderNodeSeparateXYZ'); q.put(uv, x.inputs[0]); u, v = x.outputs[0], x.outputs[1]
    def vec(*a): n = q.N('ShaderNodeCombineXYZ'); [q.put(w, n.inputs[i]) for i, w in enumerate(a)]; return n.outputs[0]
    p = vec(q.add(u, q.mul(ob, 37.)), q.add(v, q.mul(ob, 13.)), q.mul(ob, 11.))
    # the print: growth rings from an imaginary log, with the pores printed flat
    a = q.add(q.mul(q.m('SINE', q.add(q.mul(v, 9.), q.mul(pick(17.), 6.283))), .085), part(q.noise(p, (1.2, .5, 1.), 1.), .06)); b = q.add(.035, q.mul(q.m('SINE', q.add(q.mul(u, 2.1), q.mul(pick(43.), 6.283))), .036), part(q.noise(p, (1.4, .5, 1.), 2.), .04), part(q.noise(p, (7., 9., 1.), 2.), .008)); r = q.add(q.m('SQRT', q.add(q.mul(a, a), q.mul(b, b))), part(q.noise(p, (5., 160., 1.), 2.), .0007))
    s = q.m('FRACT', q.add(q.m('DIVIDE', r, .0042), part(q.noise(p, (3., 14., 1.), 1.), 4.))); early = q.mul(q.ramp(s, .0, .08), q.ramp(s, .62, .22)); lines = q.ramp(q.noise(p, (80., 2100., 1.), 2., .6), .44, .64); cloud = q.noise(p, (4., 20., 1.), 3.)
    grain = q.mul(q.cl(q.add(q.mul(early, .42), q.mul(lines, early, .55), q.mul(lines, .10), part(cloud, .25))), gi['Wood print']); dots = q.mul(q.ramp(q.cells(p, 900.).outputs['Distance'], .34, .22), q.ramp(q.noise(p, 300., 1.), .45, .55), gi['Speckle'])
    col = q.mix(q.cl(q.add(grain, q.mul(dots, .8))), gi['Colour'], gi['Print colour'])
    # use: long scuffs, pen strokes, and rings left by cups
    mid, wide, fine = q.noise(p, 60., 4.), q.noise(p, 5., 3.), q.noise(p, 1500., 2.); scuff, pen = 0., 0.
    for size, turn in (((9., 900., 1.), .15), ((800., 11., 1.), .5), ((700., 10., 1.), -.8)): t = q.N('ShaderNodeVectorRotate', rotation_type='Z_AXIS'); q.put(p, t.inputs['Vector']); t.inputs['Angle'].default_value = turn; scuff = q.m('MAXIMUM', scuff, q.mul(q.ramp(q.noise(t.outputs[0], size, 2.), .70, .78), q.ramp(q.noise(t.outputs[0], 6., 2.), .52, .68)))
    t = q.N('ShaderNodeVectorRotate', rotation_type='Z_AXIS'); q.put(p, t.inputs['Vector']); t.inputs['Angle'].default_value = 1.1; bend = q.noise(t.outputs[0], (16., 34., 1.), 1.); pen = q.mul(q.ramp(q.m('ABSOLUTE', part(bend, 1.)), .0035, .0015), q.ramp(q.noise(p, 9., 1.), .66, .69), gi['Ink marks'])
    cup = q.cells(p, 5.); d = q.m('DIVIDE', cup.outputs['Distance'], 5.); c = q.N('ShaderNodeSeparateColor'); q.put(cup.outputs['Color'], c.inputs[0]); ring = q.mul(q.ramp(q.m('ABSOLUTE', q.add(d, -.039)), .0022, .0008), q.m('LESS_THAN', c.outputs[0], .22), q.ramp(q.noise(p, 40., 2.), .40, .60), gi['Stains'])
    scuff = q.mul(q.cl(q.add(scuff, q.mul(q.ramp(q.add(at['wear'], part(mid, .7)), .50, .95), .7))), gi['Scuffs']); col = q.mix(q.mul(scuff, .22), col, (.55, .52, .48)); col = q.mix(q.mul(ring, .45), col, (.10, .055, .025)); col = q.mix(q.mul(pen, .85), col, (.012, .018, .10)); dirt = q.cl(q.add(q.mul(at['cavity'], .7), q.mul(at['grime'], q.add(.3, q.mul(mid, .8))))); col = q.mix(dirt, col, (.055, .044, .034))
    smear = q.ramp(q.noise(p, 11., 4., .6), .40, .72); dull = q.cl(q.add(.62, q.mul(gi['Shine'], -.48), q.mul(smear, .10), q.mul(scuff, .22), q.mul(ring, .15), q.mul(dirt, .2), q.mul(at['damp'], -.3))); high = q.add(q.mul(fine, .000010), q.mul(q.cells(p, 1100., 'SMOOTH_F1').outputs['Distance'], .000012), q.mul(scuff, -.000010))
    n = q.N('ShaderNodeBump'); n.inputs['Strength'].default_value = 1.; n.inputs['Distance'].default_value = 1.; q.put(high, n.inputs['Height'])
    for i, w in enumerate((col, dull, n.outputs[0])): q.put(w, out.inputs[i])
    return g


def build():
    g = group()
    for name, vals in LOOKS.items():
        m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; bs = t.nodes['Principled BSDF']; n = t.nodes.new('ShaderNodeGroup'); n.node_tree = g; n.name = n.label = NAME; n.location = (-320, 200); m.diffuse_color = (*vals[0], 1)
        for s, w in zip(n.inputs, vals): s.default_value = (*w, 1) if isinstance(w, tuple) else w
        for s, d in zip(n.outputs, ('Base Color', 'Roughness', 'Normal')): t.links.new(s, bs.inputs[d])
        m.asset_mark(); m.use_fake_user = True


if __name__ == '__main__':
    HERE = os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True); build(); bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(os.environ.get('OUT', os.path.dirname(HERE)), NAME + '.blend'), compress=True)
