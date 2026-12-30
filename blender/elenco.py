"""Quem é quem: aparência de cada personagem (as mesmas cores do jogo) e montagem para conferência."""
from escultura import *
from pecas import LUGAR, VARIA

OLHOS = dict(erick='#7a4a22', victor='#4a2a14', silva='#5a3516', ezio='#4f8a4a', bia='#5a3318', lara='#3f8f86', julia='#3f2412', nina='#7a5a2a')
ELENCO = dict(
    erick=dict(cor='#d8402f', pele='#e8b48c', cab='#4a2c1a', est='topete', sob='m', rosto=dict()),
    victor=dict(cor='#2a67c9', pele='#8d5a3b', cab='#1c1310', est='cacheado', sob='g', rosto=dict(robusto=.25)),
    silva=dict(cor='#23894a', pele='#c98d62', cab='#20160f', est='curto', sob='g', rosto=dict(robusto=.75)),
    ezio=dict(cor='#a3480c', pele='#f0c9a4', cab='#8a5a2b', est='franja', sob='m', rosto=dict(feminino=.35)),
    bia=dict(cor='#b0317f', pele='#9c6544', cab='#2a1710', est='cacheado2', sob='f', rosto=dict(feminino=1.)),
    lara=dict(cor='#00808a', pele='#f0c9a4', cab='#b5652c', est='comprido', sob='f', rosto=dict(feminino=.9, crianca=.15)),
    julia=dict(cor='#a36a00', pele='#6f4630', cab='#15100d', est='coque', sob='f', rosto=dict(feminino=1.1)),
    nina=dict(cor='#6b4bb8', pele='#dba77d', cab='#231a18', est='comprido', sob='f', rosto=dict(feminino=.8, crianca=.3)))


def abrir_pecas(pasta, grupos=('rosto', 'cabelos', 'cabelos2', 'roupas', 'acessorios')):
    for g in grupos:
        with bpy.data.libraries.load('%s/%s.blend' % (pasta, g)) as (a, b):
            b.objects = a.objects
        for o in b.objects:
            bpy.context.scene.collection.objects.link(o)
            o.hide_render = True
    # um só material por lugar de cor
    for m in list(bpy.data.materials):
        base = m.name.split('.')[0]
        if m.name != base and base in bpy.data.materials:
            m.user_remap(bpy.data.materials[base])
            bpy.data.materials.remove(m)
    return {o.name: o for o in bpy.data.objects if o.type == 'MESH'}


def lugar_cor(lugar, quem, cor):
    n = '%s_%s' % (quem, lugar)
    m = bpy.data.materials.get(n)
    if not m:
        m = bpy.data.materials[lugar].copy()
        m.name = n
        for no in m.node_tree.nodes:
            if no.type == 'MIX':
                no.inputs[6].default_value = srgb(cor)
    return m


def vestir(T, quem, pecas, cores, rosto=None, expr=None, pos=(0, 0, 0)):
    """Instancia peças com as cores e o rosto de um personagem."""
    r = []
    for n in pecas:
        o = T[n].copy()
        o.data = T[n].data.copy()
        o.name = quem + '_' + n
        bpy.context.scene.collection.objects.link(o)
        o.hide_render = False
        o.location = pos
        for i, m in enumerate(o.data.materials):
            l = m.name.split('.')[0]
            if l in cores:
                o.data.materials[i] = lugar_cor(l, quem, cores[l])
        k = o.data.shape_keys
        if k:
            for a, x in list((rosto or {}).items()):
                if 'v_' + a in k.key_blocks:
                    k.key_blocks['v_' + a].slider_max = 2
                    k.key_blocks['v_' + a].value = x
            for a, x in (expr or {}).items():
                if a in k.key_blocks:
                    k.key_blocks[a].value = x
        r.append(o)
    return r


def pecas_rosto(e):
    return ['cabeca', 'olhos', 'sobrancelhas_' + e['sob'], 'cilios_' + ('f' if e['sob'] == 'f' else 'm'), 'dentes', 'lingua', 'cabelo_' + e['est']] + (['cabelo_coque_liga'] if e['est'] == 'coque' else [])


def cores(q, e, **kw):
    c = dict(pele=e['pele'], cabelo=e['cab'], iris=OLHOS.get(q, '#5a3518'), roupa=e['cor'], acento=e['cor'], calca='#2b4a7d', mochila='#ffc933', tenis='#f3efe6')
    c.update(kw)
    return c
