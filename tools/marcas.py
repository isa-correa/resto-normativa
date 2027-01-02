"""Lo que el profesor marca en sus apuntes (Fuentes_Derecho_y_Ley39_fuente.html y Ley_40_apuntes_fuente.html) como muy preguntado, estrella o poco preguntado.

Los apuntes de Fuentes del Derecho y de la Ley 39/2015 (arts. 1 a 133 y disposiciones) están completos.
De la Ley 40/2015 van, de momento, los arts. 1 a 14 (clases 1 y 2).
Cuando se actualice el HTML, se añaden aquí las marcas nuevas y se vuelve a ejecutar tools/construir.py.

Cada marca se ata a artículos de una norma concreta (Ley 39/2015, Ley 40/2015, Código Civil, Constitución o Ley 50/1997 del Gobierno).
Una pregunta recibe la marca si su precepto cita ese artículo de esa norma
(o ese apartado: "5.3" atrapa "art. 5.3" y "art. 5.3.a)", pero no "art. 5.4").
Si a una pregunta le tocan varias, gana la de más nivel: estrella, luego clave, luego poco.
Entre dos del mismo nivel gana la que va antes en la lista: por eso las concretas van delante de las generales.
Solo se aplica a preguntas de Fuentes del Derecho, de la Ley 39/2015 y de la Ley 40/2015.

Para añadir una marca: una línea más en MARCAS con (nivel, norma, artículos, lo que dice el profesor).
Normas: L39, L40, CC (Código Civil), CE (Constitución), L50 (Ley 50/1997 del Gobierno).
Los artículos van separados por comas; "75-83" es un rango de artículos enteros.
"""
import re

NIVELES = {"estrella": 3, "clave": 2, "poco": 1}

MARCAS = [
    # ---------- Estrella ----------
    ("estrella", "L50", "24.1", "Según el profesor, este apartado tiene una trascendencia absoluta: la forma que adopta cada decisión del Gobierno y, sobre todo, su rango."),

    # ---------- Fuentes del Derecho ----------
    ("clave", "CC", "1.5", "Pregunta clásica de examen: los tratados internacionales."),
    ("clave", "CC", "2.1", "Pregunta clara de examen: la ley entra en vigor a los 20 días naturales (no hábiles) de su completa publicación, si ella no dice otra cosa."),
    ("clave", "CC", "1, 2", "Lo más preguntado del tema de fuentes: los arts. 1 y 2 del Código Civil."),
    ("clave", "CE", "81", "Pregunta clara de examen: ley orgánica y ley ordinaria tienen el mismo rango; lo que cambia es la materia."),
    ("clave", "CE", "82.1", "Primera pregunta de examen de los decretos legislativos."),
    ("clave", "CE", "82.2", "La pregunta de examen principal del apartado: ley de bases o ley ordinaria, según el texto que vaya a hacer el Gobierno."),
    ("clave", "CE", "86.2", "Datos de examen de la convalidación de los decretos-leyes por el Congreso."),
    ("poco", "L50", "26", "En clase se saltó y se retomó al llegar al art. 133 de la Ley 39/2015: el profesor dice que el procedimiento de elaboración de normas no es de lo más habitual en el examen."),

    # ---------- Ley 39/2015 ----------
    ("clave", "L39", "1.2", "Muy preguntado: qué solo puede hacer una ley y qué puede hacer un reglamento con el procedimiento."),
    ("clave", "L39", "3, 4", "Según el profesor, los arts. 3 y 4 son muy preguntados."),
    ("clave", "L39", "5.3", "Pregunta «a fuego»: cuándo hay que acreditar la representación."),
    ("clave", "L39", "7", "Pregunta «regalo», pero con trampa."),
    ("clave", "L39", "22.1", "Pregunta clara de examen: los casos de suspensión potestativa del plazo para resolver."),
    ("clave", "L39", "33", "Pregunta de examen: con urgencia se reducen a la mitad todos los plazos menos los de solicitudes y recursos."),
    ("clave", "L39", "35.1.h", "Trampa muy preguntada: en responsabilidad patrimonial solo se motiva la resolución; en el sancionador, la propuesta y la resolución."),
    ("clave", "L39", "35", "La pregunta de examen de la motivación: qué actos hay que motivar."),
    ("clave", "L39", "40.1, 40.2", "Pregunta de examen: quién notifica y en qué plazo. Ojo a la literalidad: 10 días «a partir de que el acto haya sido dictado»."),
    ("clave", "L39", "13, 53", "En el examen mezclan los derechos de las personas (art. 13) con los del interesado (art. 53): hay que saber cuál es cuál."),
    ("clave", "L39", "65", "Pregunta de examen: la responsabilidad patrimonial también puede iniciarse de oficio."),
    ("clave", "L39", "66.4, 66.5, 66.6", "Pregunta «clarísima»: el modelo masivo es un deber de la Administración y de uso voluntario; el específico es obligatorio."),
    ("clave", "L39", "67.1", "La trampa típica del supuesto práctico: el plazo de un año para reclamar."),
    ("clave", "L39", "76", "Muy preguntado: no confundir el art. 76.1 con el 76.2."),
    ("clave", "L39", "77.7", "Pregunta de examen: el informe se incluye en la propuesta de resolución no siempre, solo cuando sea el fundamento básico de la decisión."),
    ("clave", "L39", "85", "Dos trampas de supuesto práctico en la terminación de los sancionadores."),
    ("clave", "L39", "87", "Muy preguntado: las actuaciones complementarias."),
    ("clave", "L39", "75-83", "La instrucción es, según el profesor, de lo más preguntado, en la práctica y en la oposición."),

    # ---------- Ley 39/2015, arts. 88 a 111 (finalización, ejecución y revisión de oficio) ----------
    ("estrella", "L39", "91.3", "«Super IMP», pregunta clarísima de examen y de supuesto práctico: pasados seis meses desde el inicio sin resolución ni acuerdo, silencio desestimatorio. Es uno de los cuatro casos de silencio negativo del art. 24."),
    ("clave", "L39", "92", "Marcado como IMP: resuelve el Ministro respectivo (no el Secretario de Estado). El Consejo de Ministros solo en los casos del art. 32.3 de la Ley 40/2015 o si una ley lo dispone."),
    ("clave", "L39", "94.2", "Marcado como IMP: el desistimiento o la renuncia de uno de varios firmantes solo le afecta a él."),
    ("clave", "L39", "95.1", "Pregunta de examen: la advertencia y los 3 meses. Y contra la resolución que declara la caducidad sí caben recursos, que es donde se falla."),
    ("clave", "L39", "95.3", "Marcado como IMP: la caducidad no produce por sí sola la prescripción y el procedimiento caducado no la interrumpe."),
    ("clave", "L39", "96.2", "Marcado como IMP: si alguno de los interesados se opone expresamente, se sigue la tramitación ordinaria."),
    ("clave", "L39", "96.5", "Único caso en que no cabe oposición expresa: el sancionador que se puede calificar como leve."),
    ("clave", "L39", "96", "La tramitación simplificada se usa poco en la práctica, pero en los exámenes sí aparece, incluso en el supuesto práctico."),
    ("clave", "L39", "100", "La principal pregunta de examen del capítulo de ejecución: los cuatro medios de ejecución forzosa y la proporcionalidad."),
    ("clave", "L39", "106.1", "Marcado como IMP: la nulidad se declara en cualquier momento, de oficio o a solicitud, y con dictamen favorable del Consejo de Estado."),
    ("clave", "L39", "106.3", "Marcado como IMP: se inadmiten a trámite, motivadamente y sin dictamen, las solicitudes sin fundamento."),
    ("clave", "L39", "106.5", "Marcado como IMP: seis meses. De oficio caduca; a solicitud del interesado se entiende desestimada."),
    ("clave", "L39", "107.2", "Pregunta de examen: la lesividad no puede declararse pasados 4 años desde que se dictó el acto. Y la declaración de lesividad no es recurrible (marcado como IMP)."),
    ("poco", "L39", "110", "Anotación del profesor: «No lo preguntan mucho»."),

    # ---------- Ley 39/2015, arts. 112 a 133 (recursos administrativos e iniciativa legislativa y potestad reglamentaria) ----------
    ("estrella", "L39", "114", "«Artículo estrella» del capítulo de recursos: qué actos ponen fin a la vía administrativa. Y poner fin a la vía administrativa no es ser firme. Trampa típica: el acto de un Director General solo pone fin a la vía si es en materia de personal."),
    ("clave", "L39", "112.2", "Marcado como IMP: solo una ley puede sustituir la alzada o la reposición, con órganos colegiados no sometidos a instrucciones jerárquicas."),
    ("clave", "L39", "112.4", "Pregunta que sale: las reclamaciones económico-administrativas se rigen por su legislación específica."),
    ("clave", "L39", "115.2, 115.3", "Marcado como IMP y pregunta «regalo»: el error o la ausencia de calificación del recurso no impide tramitarlo; y quien causa un vicio no puede alegarlo."),
    ("clave", "L39", "118.3", "Marcado como IMP: no son documentos nuevos el recurso, los informes, las propuestas ni lo aportado antes de la resolución."),
    ("poco", "L39", "120", "Anotación del profesor: artículo «muy poco importante»."),
    ("clave", "L39", "122", "Marcado como IMP: la alzada, 1 mes para interponerla, 3 meses para resolver, y contra su resolución solo cabe el extraordinario de revisión."),
    ("clave", "L39", "125.1", "Marcado como IMP: el extraordinario de revisión se presenta ante el órgano que dictó el acto, que también lo resuelve."),
    ("clave", "L39", "126", "Marcado como IMP: se puede inadmitir sin dictamen del Consejo de Estado, y a los 3 meses sin resolución se entiende desestimado."),
    ("clave", "L39", "128.2", "Clara pregunta de examen: lo que un reglamento no puede hacer (tipificar infracciones, establecer sanciones, tributos ni prestaciones públicas)."),
    ("clave", "L39", "129", "Pregunta de examen: los seis principios de buena regulación. Ojo a que eficacia no es eficiencia."),
    ("clave", "L39", "133.4", "Clara pregunta de examen: cuándo se puede prescindir de la consulta, la audiencia y la información públicas y cuándo se omite solo la consulta."),
    # ---------- Ley 40/2015, arts. 1 a 7 (clase 1: título preliminar, capítulos I y II, sección 1.ª) ----------
    ("clave", "L40", "3.1", "Marcado como IMP: el apartado 1 está casi copiado del art. 103.1 CE. Los cinco principios del primer párrafo son EJDDC (eficacia, jerarquía, descentralización, desconcentración y coordinación); la eficiencia no está ahí, aparece después, en la letra j). Las letras h), i) y j) (eficacia, economía y eficiencia) van marcadas con «+ IMP»; las letras a) a g), según el profesor, «no las han preguntado nunca»."),
    ("clave", "L40", "3.4", "Marcado como IMP y pregunta literal de examen: cada Administración Pública actúa con personalidad jurídica única. Los ministerios y las direcciones generales no tienen personalidad propia: si demandas, es a la AGE en conjunto."),
    ("clave", "L40", "5", "Artículo marcado como IMP: qué es un órgano administrativo (art. 5.1), quién delimita los órganos (5.2), los tres requisitos para crearlos (5.3) y la prohibición de duplicarlos (5.4)."),
    ("clave", "L40", "6.1", "Clara pregunta de examen según el profesor: las instrucciones y órdenes de servicio no siempre se publican, solo si una disposición específica lo establece o se estima conveniente por razón de sus destinatarios o de sus efectos."),
    # ---------- Ley 40/2015, arts. 8 a 14 (clase 2: competencia y técnicas para cambiarla de manos) ----------
    ("clave", "L40", "8.3", "Marcado como IMP con el aviso «cuidado, induce a error»: si la norma atribuye la competencia a una Administración sin decir el órgano, instruyen y resuelven los órganos INFERIORES competentes por materia y territorio (el test pone «superiores» a propósito). Si hay varios, el superior jerárquico común."),
    ("clave", "L40", "8.1", "Artículo marcado como IMP. Anotación del profesor: «no altera elementos sustantivos pero determinantes». Es irrenunciable salvo delegación o avocación, y delegación, encomienda, delegación de firma y suplencia no cambian la titularidad pero sí los elementos determinantes de su ejercicio."),
    ("clave", "L40", "8.2", "Artículo 8 marcado como IMP. Dicho en clase: la desconcentración es la única técnica que cambia la titularidad (el secretario de Estado deja de ser el titular y pasa a serlo el director general). Solo va hacia órganos jerárquicamente dependientes."),
    ("clave", "L40", "8", "Artículo marcado como IMP. Dicho en clase: de todas las técnicas para cambiar la competencia de manos, solo la desconcentración cambia la titularidad; delegación, encomienda, delegación de firma y suplencia no."),
    ("clave", "L40", "9.2", "Pregunta de examen: lo que en ningún caso se puede delegar. Ojo: se puede delegar resolver una alzada, pero no en el mismo órgano que dictó el acto recurrido."),
    ("clave", "L40", "9.5", "Marcado en los apuntes: subdelegar solo lo autoriza una Ley. Y el dictamen o informe preceptivo es un momento: antes de emitirse se puede delegar la resolución, después no."),
    ("clave", "L40", "9.3", "Lo típico del examen: la delegación y su revocación se publican. La delegación de firma y la suplencia no, y la avocación se notifica."),
    ("clave", "L40", "9", "Artículo marcado como IMP. Dicho en clase: el régimen de autorizaciones del art. 9.1 es complejo y poco preguntado; basta saber que lo aprueba el superior del delegante y, si no hay relación jerárquica, el superior común."),
    ("clave", "L40", "10", "Artículo marcado como IMP (solo un asunto, no el ejercicio entero). La avocación se notifica, no se publica; contra el acuerdo no cabe recurso, pero se impugna en el recurso contra la resolución final. Con delegación en un órgano no dependiente, solo avoca el delegante."),
    ("clave", "L40", "11.3", "Pregunta de examen según el profesor: misma Administración, lo que diga su normativa o, si no, acuerdo expreso; distintas Administraciones, convenio. En ambos casos se publica para su eficacia."),
    ("clave", "L40", "11.2", "Pregunta de examen: la encomienda no cede la titularidad ni los elementos sustantivos. Ojo a la palabra: el art. 8.1 dice «determinantes». Dicho en clase: si la pregunta dice «determinantes» se alteran, si dice «sustantivos» o «titularidad» no."),
    ("clave", "L40", "11", "Artículo marcado como IMP. La encomienda no puede ser un contrato: lo que se pueda contratar con una empresa se contrata y se rige por la legislación de contratos."),
    ("clave", "L40", "12", "Artículo marcado como IMP, con «IMP» en los límites del art. 9. Se delega la firma solo en titulares de órganos o unidades «que de ellos dependan»; no altera la competencia, no se publica y en lo firmado se hace constar la delegación y la autoridad de procedencia."),
    ("clave", "L40", "13", "Artículo marcado como IMP. Cuatro falsas típicas: que no se pueda suplir en abstención o recusación, que altere la competencia, que se publique y que no haya que hacerla constar. Sin suplente, designa el órgano inmediato superior."),
    ("estrella", "L40", "14", "Marcado como «Muy IMP» y, según el profesor, el artículo más importante y más largo de la clase: se pregunta a menudo. El órgano incompetente remite directamente; el interesado tiene dos opciones (declinar o requerir de inhibición); el conflicto de atribuciones exige misma Administración, sin jerarquía y procedimiento no finalizado."),
]

BLOQUES_L39 = {"interesados", "actividad", "plazos", "actos", "nulidad", "iniciacion", "instruccion",
               "finalizacion", "revision", "recursos", "iniciativa"}
BLOQUES_L40 = {"sector", "organos", "responsabilidad", "interadministrativas"}


def _specs(texto):
    """'40.1, 40.2' -> [('40', '1'), ('40', '2')]; '75-83' -> un spec por artículo."""
    res = []
    for parte in texto.split(","):
        parte = parte.strip()
        m = re.fullmatch(r"(\d+)-(\d+)", parte)
        if m:
            res += [(str(a), "") for a in range(int(m.group(1)), int(m.group(2)) + 1)]
        else:
            art, _, ap = parte.partition(".")
            res.append((art, ap))
    return res


def _norma(trozo):
    if re.search(r"Ley\s*39/2015|\bLPAC", trozo):
        return "L39"
    if re.search(r"Ley\s*40/2015|\bLRJSP", trozo):
        return "L40"
    if re.search(r"C[óo]digo Civil|\bCC\b", trozo):
        return "CC"
    if re.search(r"Ley\s*50/1997|Ley del Gobierno", trozo):
        return "L50"
    if re.search(r"\bCE\b|Constituci[óo]n", trozo):
        return "CE"
    if re.search(r"\bLey\b|\bRD\b|\bReal Decreto\b|\bLRJSP\b", trozo):
        return "otra"
    return None


def citas(precepto, por_defecto):
    """Artículos que cita un precepto, con su norma: 'Art. 86 CE y art. 24.1.a) de la Ley 50/1997'
    -> {('CE','86',''), ('L50','24','1.a')}. Sin norma escrita se toma la del bloque."""
    res = set()
    for trozo in re.split(r";|\s+y\s+(?=arts?\b)|,\s*(?=arts?\b)", precepto, flags=re.I):
        m = re.search(r"\barts?\b\.?\s*(.*)", trozo, re.I)
        if not m:
            continue
        norma = _norma(trozo) or por_defecto
        if not norma:
            continue
        nums = re.split(r"\s(?:de la|del|de)\s|\bCE\b|\bCC\b|\bLey\b|Constituci", m.group(1))[0]
        for n in re.finditer(r"(\d+)((?:\.\w+)*)\)?(?:\s*(?:a|-)\s*(\d+))?", nums):
            a = int(n.group(1))
            if n.group(3) and not n.group(2):
                b = int(n.group(3))
                if b - a <= 20:
                    res.update((norma, str(x), "") for x in range(a, b + 1))
                continue
            res.add((norma, str(a), n.group(2).lstrip(".")))
    return res


def _toca(cita, norma, spec):
    c_norma, art, ap = cita
    s_art, s_ap = spec
    if c_norma != norma or art != s_art:
        return False
    return not s_ap or ap == s_ap or ap.startswith(s_ap + ".")


def marca(p):
    """Devuelve {'nivel': ..., 'nota': ...} o None."""
    bloque = p.get("bloque", "")
    solo_l40 = bloque in BLOQUES_L40  # en los bloques de Ley 40 solo cuentan las marcas de la Ley 40
    if bloque == "fuentes":
        defecto = None
    elif bloque in BLOQUES_L39:
        defecto = "L39"
    elif bloque in BLOQUES_L40:
        defecto = "L40"
    else:
        return None
    cs = citas(p.get("precepto") or "", defecto)
    mejor = None
    for nivel, norma, arts, nota in MARCAS:
        if solo_l40 and norma != "L40":
            continue
        if any(_toca(c, norma, s) for c in cs for s in _specs(arts)):
            if not mejor or NIVELES[nivel] > NIVELES[mejor[0]]:
                mejor = (nivel, nota)
    return {"nivel": mejor[0], "nota": mejor[1]} if mejor else None
