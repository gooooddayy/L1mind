# L1mind — Sistema de Pensamiento y Ejecución L1

[简体中文（主）](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Español**

**Una app web de un solo archivo, sin conexión, más un skill de agente de IA: convierte «pensarlo bien» en un proceso de 10 pasos con puertas de control, e incluye un inventario de 1547 herramientas de pensamiento.**

> Primero el nivel → definir → elegir flujo → armar herramientas (1 principal · 1 respaldo · 1 verificador) → divergir → puerta de convergencia → ejecutar → puerta de error → salida en tres capas.  
> No se trata de maximizar el análisis ni de usar todas las herramientas: se trata de **pensar con límites**.

[![GitHub Pages](https://img.shields.io/badge/%E5%9C%A8%E7%BA%BF%E4%BD%93%E9%AA%8C-GitHub%20Pages-1f5fa8)](https://gooooddayy.github.io/L1mind/)
[![Release](https://img.shields.io/badge/release-v1.0.0-b0432c)](https://github.com/gooooddayy/L1mind/releases)

**Descargar el skill de IA**: [`dist/l1mind-skill-v1.0.0.zip`](dist/l1mind-skill-v1.0.0.zip)

---

## Contenido

- [Qué resuelve](#qué-resuelve)
- [Inicio rápido](#inicio-rápido)
- [El proceso de 10 pasos](#el-proceso-de-10-pasos)
- [Nueve niveles V1–V9](#nueve-niveles-v1v9)
- [La matriz de 1547 herramientas](#la-matriz-de-1547-herramientas)
- [Armar herramientas](#armar-herramientas-1-principal-1-respaldo-1-verificador)
- [Mapa de experiencia por rol](#mapa-de-experiencia-por-rol)
- [Skill de IA](#skill-de-ia)
- [El centro de control de 14 páginas](#el-centro-de-control-de-14-páginas)
- [Historial de versiones](#historial-de-versiones)
- [Palabras clave](#palabras-clave)
- [Estructura del repositorio](#estructura-del-repositorio)
- [Licencia](#licencia)
- [English](#english)

---

## Qué resuelve

| Fallo habitual | Cómo lo trata L1mind |
|---|---|
| Saltar a la solución antes de encuadrar el problema | **Calibración de nivel (etapa 0) + 01 encuadre en 7 campos** (hechos / supuestos / por verificar separados): primero el riesgo en juego, la reversibilidad y la exposición a la ruina |
| Muchas herramientas, pero la equivocada — o siempre la misma | La matriz se consulta por «columna de uso × capa», con la regla **1 principal + 1 respaldo + 1 verificador**: el respaldo cubre una premisa rota y el verificador no homólogo evita la autoconsfirmación |
| Concluir antes de pensar lo suficiente | **04A divergencia: sin tope y sin puntuación → puerta de convergencia C → 04B ejecución convergente** |
| Parar antes o bajar de nivel sin decir por qué | **Frase de prueba de parada** obligatoria: «hacer X a continuación no cambiaría Y, porque Z» |
| Informes que crecen y nadie lee | La etapa 06 fuerza **L1 frase de decisión / L2 evidencia y disenso / L3 rastro**; lo que excede la capacidad baja de capa |
| Una IA que reparte «verdades de manual» | El skill fija las reglas: primero el nivel, escanear todo antes de armar, cada paso deja un artefacto en papel, las herramientas solo producen objetos intermedios, la frase de decisión la escribe la persona |

## Inicio rápido

**Instalar el skill de IA (WorkBuddy / herramientas compatibles con Agent Skills)**

```bash
# 1) Descargar y descomprimir
 #    dist/l1mind-skill-v1.0.0.zip  → se descomprime en la carpeta l1mind/
# 2) Copiar al directorio de skills (Windows)
#    C:\Users\<usuario>\.workbuddy\skills\l1mind\
#    Debe contener: SKILL.md, scripts\lookup.py, assets\思考执行体系·单文件总控.html (más LICENSE y LICENSE-CONTENT)
# 3) Reiniciar WorkBuddy — «L1思考执行体系（l1mind）» aparece en la lista de skills
# 4) Verificar (opcional)
python scripts/lookup.py stats
```

Una vez instalado, basta preguntar: 「帮我按 L1 的流程分析一下该不该换工作」 (*«analiza si debo cambiar de trabajo con el proceso L1»*).

## El proceso de 10 pasos

```
0 calibración de nivel → 01 encuadre → 01.5 mandato → 02 elegir flujo → 03 armar herramientas
        → 04A divergir → puerta de convergencia C → 04B converger → 05 puerta de error (tres estados) → 06 salida
```

| Paso | Qué ocurre | Salida / condición de paso |
|---|---|---|
| **0 calibración de nivel** | Juzgar riesgo en juego, reversibilidad, exposición a la ruina y objetivo principal; elegir V1–V9 | Nivel. La calibración no tiene límite de tiempo (solo V4 puede detener la hemorragia primero) |
| **01 encuadre** | Tarjeta de problema en 7 campos: situación / brecha de meta / tipo de problema / restricciones / reversibilidad y costo / entregable / aceptación y vacíos de información | Tarjeta de problema |
| **01.5 verificación de mandato** | F01–F12: para quién es, anti-metas, orden de prioridad, límites duros, contrato de salida, referencia de decisión | Fija F07 / F03 / F04 |
| **02 elegir flujo** | Tres objetos de interfaz: objetivo principal / caja de tiempo / presupuesto de herramientas; tabla de interfaces por paso | Tarjeta de flujo |
| **03 armar herramientas** | Escanear todo el pool de candidatos → fijar la columna de uso principal → tomar 1 principal + 1 respaldo + 1 verificador en capas distintas → tarjeta de tres casillas → verificación de interfaz y presupuesto | Tabla de herramientas (≤ 3 por paso, solo en 04B) |
| **04A divergir** | Construir el pool de opciones y los criterios de evaluación; sin tope de herramientas, sin puntuar | Pool de opciones |
| **Puerta de convergencia C** | Decidir si la divergencia alcanza; si no, seguir divergiendo | Solo entonces se pasa a 04B |
| **04B converger** | Recorrer la tabla de herramientas fila por fila; cada paso deja un artefacto intermedio | Artefactos intermedios |
| **05 puerta de error** | Triaje en tres estados: error real → rehacer lo mínimo; sin terminar → completar; aceptable → liberar con anotación | Anotación de liberación |
| **06 salida** | Conclusión L1 / evidencia L2 / rastro L3, reproducción de la ruta, cuatro marcas de aceptación | Salida en tres capas |

**Tres reglas duras**: el presupuesto de herramientas solo limita 04B (1 principal + 1 respaldo + 1 verificador, como máximo 3); el orden de arbitraje de conflictos es «límite duro > objetivo principal > velocidad»; el riesgo de ruina tiene veto (detiene la apuesta, no invalida el análisis ya hecho).

## Nueve niveles V1–V9

| Nivel | Nombre | Objetivo principal | Cuándo usarlo |
|---|---|---|---|
| V1 | Chequeo rápido ligero | Rapidez y bajo costo | Decisiones pequeñas y reversibles del día a día, 3–10 minutos |
| V2 | Versión completa · bucle de seis etapas | Corrección y entregabilidad | Proyectos / propuestas / estudios con entregable (nivel por defecto) |
| V3 | Versión de rendimiento · equipo rojo completo | Robustez y protección a la baja | Irreversible, gran apuesta, posible ruina |
| V4 | Parada de emergencia | Supervivencia y velocidad para limitar pérdidas | Hay una crisis en curso; primero un vendaje reversible |
| V5 | Exploración · embudo de doble diamante | Velocidad de aprendizaje y opcionalidad | Dirección incierta, hace falta algo nuevo |
| V6 | Consenso y coordinación | Acuerdo y ejecutabilidad | Varias partes, desacuerdo, debe aterrizar |
| V7 | Cumplimiento y auditoría | Explicable, trazable, demostrable | Alta regulación, rendición de cuentas |
| V8 | Procedimiento estándar | Rendimiento, costo y consistencia | Repetición de alta frecuencia, hace falta consistencia |
| V9 | Revisión y calibración | Aprendizaje y calibración | Post-mortems, recalibrar el juicio |

## La matriz de 1547 herramientas

**Las filas son la escala de abstracción y costo; las columnas son la función; el dominio es solo un índice de procedencia.**

| Capa | Nombre | Pregunta que responde | Entradas |
|---|---|---|---|
| L1 | Meta · paradigmas | ¿Por qué creerlo? | 123 |
| L2 | Juicio · modelos mentales | ¿Cómo pensar? | 323 |
| L3 | Estructura · marcos | ¿Cómo disponerlo? | 320 |
| L4 | Proceso · métodos | ¿En qué orden? | 316 |
| L5 | Fórmula · modelos | ¿Qué se puede calcular? | 311 |
| L6 | Acción · listas y movimientos | ¿Qué hacer ahora? | 154 |

- Seis columnas de uso: `explicar / descomponer / generar / elegir / prevenir error / advertir`; una herramienta puede ocupar varias y **264 entradas** también cuelgan de otra capa (`x`).
- **1547 entradas** = 1326 herramientas / modelos generales + 221 entradas de experiencia por rol.
- **244 tarjetas de anatomía** (incluye 12 tarjetas de pensamiento y arquitectura por rol + 4 tarjetas troncales generales) con 23 campos cada una: premisas, límites, condiciones de fallo, semántica / corolarios / supuestos implícitos / implicaciones de valor, costo, criterios de verificación — sin ninguna discrepancia con la matriz en capa / columnas de uso / dominio / capa múltiple.
- Los tipos de tarjeta usan exactamente **8 valores canónicos**: metáfora conceptual / modelo mental / marco analítico / metodología / marco de decisión / lista de verificación / modelo formal / paradigma meta (término paraguas).

## Armar herramientas: 1 principal, 1 respaldo, 1 verificador

- **Escanear todo**: recorrer el pool completo por columna de uso + capas (sin tope, sin podar) — el barrido es para elegir, no para usarlo todo.
- **Armar (solo 04B)**: **principal** (sostiene la salida del paso) / **respaldo** (sustituye si la premisa de la principal se rompe o faltan recursos; nunca el mismo paradigma) / **verificador** (chequeo no homólogo; no debe compartir datos, sesgo o cadena de incentivos con la principal). **Un respaldo no es un verificador**: las tres vienen de fuentes distintas.
- **Rellenar solo tres casillas en el sitio**: premisa y disparador / cómo usarla / criterios de verificación; si las interfaces no conectan, añadir una herramienta-puente, **nunca una cuarta**.
- Antipatrones: buscarle un uso a una herramienta ya elegida / revolver por dominio / principal, respaldo y verificador de la misma fuente / meter el presupuesto de 3 en 04A / tomar sin verificar / cambiar de principal sin dejar razón escrita.

## Mapa de experiencia por rol

**57 roles · 7 familias · 221 entradas de experiencia por rol**, todas entran en la matriz con los campos habituales (nombre / capa / columnas de uso / dominio / resumen de una línea) con prefijo de dominio `岗位·`; la página del mapa de roles añade otra vista.

| Familia | Entradas | Roles representativos |
|---|---|---|
| Crecimiento y operaciones | 54 | Optimizador de pauta, operaciones de e-commerce, live commerce, contenido, dominio privado, comunidad, eventos, canales y distribución, marketing de marca |
| Ventas y servicio | 31 | Ventas de cuentas clave, ventas telefónicas / en línea, asesor de tienda, gerente de tienda, customer success (CSM), jefe de soporte, asesor patrimonial, bróker inmobiliario, asesor automotriz |
| Producto e I+D | 27 | PM de consumo / B2B, investigación de usuarios, diseño de interacción / visual, analista de datos, jefe de proyecto, ingeniero, QA / DevOps / seguridad |
| Entrega y manufactura | 24 | Planificación de suministro, compras, almacén y logística, producción, calidad, equipos / EHS, proyectos de ingeniería |
| Funciones y riesgo | 33 | Contabilidad, FP&A, tesorería / impuestos, auditoría y control interno, legal, HRBP / reclutamiento, formación / OD, compensación / administración |
| Investigación y decisiones | 23 | Analista de industria, consultor, estrategia, inversión PE / VC, riesgo de crédito, suscripción y siniestros de seguros, precios / revenue management, trading / quant |
| Especialistas de industria | 29 | Cadenas de restauración, retail, hotelería y turismo, salud, educación, legal / inmobiliario / automotriz, videojuegos, agro / energía / sector público |

> Lente central: **muchos roles practican el mismo oficio; unos se inclinan a la conversión, otros a la retención, otros a la eficiencia y otros al control de riesgo.**  
> Ej.: el embudo de conversión de operaciones = el pipeline de ventas = el embudo de reclutamiento; el marketing de ciclo de vida en dominio privado = las renovaciones de customer success = el recall de recompra de una tienda.
> El núcleo de estas entradas de rol es el pensamiento y la arquitectura (posición en la cadena, variables clave, orden de los trade-offs), no guiones específicos del puesto; 12 de ellas ya son tarjetas de anatomía de 23 campos (漏斗诊断 / 生命周期营销 / 用户分层运营 / 留存曲线 / 保本 ROI / SPIN 销售法 / 客户健康分 / 需求优先级排序 / S&OP 产销协同 / 尽职调查 / 动态定价 / 单店模型 UE), acompañadas de 4 tarjetas troncales generales (转化漏斗 / 用户生命周期 / RFM 模型 / NPS 净推荐值).

## Skill de IA

El skill `l1mind` = `SKILL.md` (reglas de operación y uso) + `scripts/lookup.py` (consulta de solo lectura, sin dependencias) + `assets/` (instantánea del centro de control; fuente de datos de respaldo).

```bash
python scripts/lookup.py stats                                  # 1547 / 264 / 132 / 244 + 6×6 + distribución de kind
python scripts/lookup.py search 漏斗 --d 岗位 --limit 20         # busca en matriz + tarjetas (★ = tiene tarjeta de anatomía)
python scripts/lookup.py pool --f 2 --l 4                        # pool de candidatos entre capas tras fijar la columna de uso
python scripts/lookup.py card "MVP 最小化可执行"                  # tarjeta completa de 23 campos; sin tarjeta: entrada + guía de seis pasos
python scripts/lookup.py versions                                # configuración por defecto de los nueve niveles
python scripts/lookup.py sync                                    # refrescar la instantánea assets/ tras editar el maestro
```

- Prioridad de fuentes de datos: `--html ruta` → variable de entorno `SZXT_HTML` → instantánea `assets/` (incluida, funciona en cualquier máquina).
- Filtros: `--l capa`, `--f columna de uso`, `--d dominio` (p. ej. `--d 岗位` lista todas las entradas de rol), `--limit`.

## El centro de control de 14 páginas

| # | Página | Propósito |
|---|---|---|
| ⓪ | Toda la cadena en una página | Cadena de 10 pasos + nueve niveles + reglas duras + rejilla 6×6 + accesos directos (inicio por defecto) |
| ① | Nivel 0 · manual de nueve niveles | Aplicación, tiempo, objetivo principal, salida y trampas de V1–V9 |
| ② | Encuadre · elección de flujo — dos puertas frontales | Encuadre 01 en 7 campos → 01.5 → 02 elección de flujo |
| ③ | Hoja de mandato 01.5 | Límites, metas y alineación de salida F01–F12 |
| ④ | Armar herramientas — tarjeta en el sitio | Fijar columna de uso → 1 principal, 1 respaldo, 1 verificador → tres casillas → verificación de interfaz y presupuesto |
| ⑤ | Matriz de herramientas de pensamiento | 1547 entradas, 6 capas × 6 usos, búsqueda, filtro, saltos entre filas |
| ⑥ | Biblioteca de tarjetas de anatomía | 244 tarjetas × 23 campos |
| ⑦ | Anatomía · movimientos estándar y plantilla | Formulario QA de 23 campos |
| ⑧ | Optimización de ejecución · mapa de conflictos y complementos | Qué herramienta gana un conflicto y cómo se complementan |
| ⑨ | Ejecución · puerta de error y anti-truncado | 04A → puerta C → 04B → 05 tres estados |
| ⑩ | Salida · reproducción de ruta y estructura adaptativa | Salida L1 / L2 / L3 + cuatro marcas de aceptación |
| ⑪ | Centro de configuración de reglas | Editar reglas, exportar/importar, vigentes en local |
| ⑫ | Mapa de experiencia por rol | 57 roles × 7 familias: posición en la cadena, inclinación a conversión / retención / eficiencia / riesgo, roles homólogos |
| ⑬ | Manual del sistema | Introducción · principios · funciones · flujo · estructura · uso · límites · versiones · trampas · disyuntivas entre nodos |

![Vista previa de la página de resumen](docs/preview-overview.png)

> L1mind es un sistema de pensamiento y ejecución en un solo archivo y sin conexión: **inventario de herramientas × mecanismo de armado con contrapesos complementarios × flujo de ejecución con puertas × experiencia por rol × manual del sistema** en un solo HTML, más un skill de IA de consulta en solo lectura.

## Historial de versiones

- **v1.0.0** (2026-12-29) Versión oficial: 1547 entradas en la matriz (1326 herramientas / modelos generales + 221 entradas de experiencia por rol), 244 tarjetas de anatomía (incl. 12 tarjetas de pensamiento y arquitectura por rol + 4 tarjetas troncales generales); centro de control de 14 páginas (⓪–⑬); un único skill `l1mind` (`skill/` con `SKILL.md`, `scripts/lookup.py` y la instantánea `assets/`); README multilingüe (maestro en chino + EN / JA / KO / ES); licencia dual: código MIT + contenido CC BY-NC-SA 4.0.

## Palabras clave

modelos mentales · modelos de pensamiento · herramientas de pensamiento · marco de toma de decisiones · proceso de decisión · sesgo cognitivo · 100 modelos mentales de Charlie Munger · modelos mentales múltiples · análisis de problemas · retrospectiva · prevención de errores · lista de verificación · experiencia por rol · embudo de conversión · ciclo de vida del usuario · curva de retención · archivo único · web sin conexión · sin red · base de conocimiento · segundo cerebro · skill de IA · WorkBuddy Skill · Claude Code Skill · Agent Skill

中文: 思维模型 · 思考工具 · 决策框架 · 决策流程 · 认知偏差 · 查理芒格 100 个思维模型 · 多元思维模型 · 问题分析 · 复盘 · 防错 · 岗位经验 · 单文件 · 离线网页 · 不联网 · 知识库 · 第二大脑 · AI Skill

mental models · thinking models · thinking toolkit · decision-making framework · decision journal · cognitive bias checklist · problem-solving framework · second brain · personal knowledge base · AI agent skill · WorkBuddy skill · Claude Code skill · single-file HTML · offline · no dependencies · Chinese · Munger 100 mental models · role playbooks · operations funnel · retention curve · anatomy cards

## Estructura del repositorio

```
L1mind/
├─ index.html                              ← centro de control (14 páginas embebidas, inicio de GitHub Pages, 1.4 MB en un archivo)
├─ skill/
│  ├─ SKILL.md                             ← reglas + uso + comandos
│  ├─ scripts/lookup.py                    ← consulta de solo lectura sin dependencias (stats/search/pool/card/versions/sync)
│  └─ assets/思考执行体系·单文件总控.html      ← instantánea del centro de control (mismo origen que index.html)
├─ dist/
│  └─ l1mind-skill-v1.0.0.zip              ← paquete del skill (al descomprimir la carpeta l1mind/), publicado en Releases
├─ docs/
│  ├─ preview-*.png                        ← vistas previas de páginas
│  └─ social-preview-1280x640.png          ← vista previa social
├─ LICENSE                                 ← código: MIT
├─ LICENSE-CONTENT                         ← contenido: CC BY-NC-SA 4.0
├─ README.md                               ← maestro en chino
├─ README.en.md · README.ja.md · README.ko.md · README.es.md
└─ 思考执行体系·单文件总控.html              ← copia idéntica del centro de control (mismo MD5 que index.html)
```


## Licencia

| Parte | Cubre | Licencia |
|---|---|---|
| **Código** | `skill/scripts/lookup.py`, scripts y estilos de `index.html` | [MIT](LICENSE) |
| **Contenido** | los datos de la matriz de 1547 entradas, 244 tarjetas de anatomía, experiencia de 57 roles, manual del sistema, textos de página, `skill/SKILL.md`, imágenes de vista previa en `docs/` | [CC BY-NC-SA 4.0](LICENSE-CONTENT) |

- **Gratis (no comercial)**: estudio personal, investigación, compartir y modificar sin fines comerciales — con atribución, indicando cambios y compartiendo derivados bajo la misma licencia.
- **Licencia comercial requerida**: formación corporativa, cursos / comunidades de pago, servicios a clientes, integración en SaaS o productos comerciales — abre un [issue](https://github.com/gooooddayy/L1mind/issues) o contacta a [@gooooddayy](https://github.com/gooooddayy). La licencia CC no es exclusiva; el titular puede licenciar por separado.
- **Formato de atribución**: `L1mind · L1 思考执行体系 — https://github.com/gooooddayy/L1mind (CC BY-NC-SA 4.0)`
- Este es un documento de metodología personal y un conjunto de herramientas; no constituye asesoramiento de inversión, legal, médico ni psicológico — consulta al profesional correspondiente para decisiones importantes.
- La app web de un solo archivo se ejecuta íntegramente en local, sin red y sin subir datos; las reglas viven solo en tu navegador.

---

## English

**L1mind — an offline, single-file "Thinking-Execution System" + an AI agent skill that turns "thinking it through" into a 10-step, gate-checked process.**

It ships in two forms:

- **`index.html`** — a 14-page, zero-dependency, single-file web app (~1.4 MB, opens straight in a browser, no network needed; rules are stored in your own browser).
- **`l1mind` skill** — a folder with `SKILL.md`, a zero-dependency lookup CLI (`scripts/lookup.py`) and a snapshot of the web app. Unzip [`dist/l1mind-skill-v1.0.0.zip`](dist/l1mind-skill-v1.0.0.zip) into your agent's skills directory (e.g. `~/.workbuddy/skills/l1mind/`) and restart.

**The 10-step process**

`0 tier → 01 define → 01.5 mandate → 02 choose flow → 03 arm tools (1 primary + 1 backup + 1 independent verifier) → 04A diverge → Gate C → 04B converge → 05 error gate → 06 three-layer output`

**What's inside**

- **1547 entries in a 6-layer × 6-use matrix** (explain · decompose · generate · choose · prevent-error · warn): 1326 general tools / models (incl. 35 Munger-100 models added to complete the set) + **221 role playbooks across 57 roles in 7 families**.
- **244 anatomy cards** (incl. 12 role thinking-and-architecture cards + 4 general backbone cards) with 23 fields each: premises, boundaries, failure conditions, costs, verification criteria.
- **9 decision tiers (V1–V9)** and **1 primary + 1 backup + 1 independent verifier** — three different sources, so a backup can't double as the verifier (guards against tool misuse, single-tool bias and self-confirmation).
- **Gates that stop sloppy shortcuts**: a convergence gate that blocks premature convergence, a tri-state error gate, and a mandatory "stop-proof sentence" if you stop early: *"doing X next would not change Y, because Z"*.
- **57-role experience map** (7 families): different roles share the same craft — some lean toward conversion, some toward retention, some toward efficiency, some toward risk control.
- **Zero-dependency lookup CLI** for agents: `stats / search / pool / card / versions / sync`.


**License**: code [MIT](LICENSE) · content [CC BY-NC-SA 4.0](LICENSE-CONTENT). Personal / non-commercial use is free with attribution; commercial use (corporate training, paid courses, client work, SaaS or product integration) needs a separate commercial license — open an issue.

**Keywords**: mental models, thinking models, decision-making framework, cognitive bias checklist, second brain, AI agent skill, WorkBuddy skill, Claude Code skill, single-file HTML, offline, Chinese, Munger 100 mental models, role playbooks, decision journal, problem-solving framework.