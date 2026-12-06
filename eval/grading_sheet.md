# Blind grading sheet

20 of the 35 answers in `eval/answers.jsonl`, to grade by hand before reading the judge's verdicts.
This file holds no verdict and no reason of the judge.

- **Sample.** Stratified by kind: 7 multi, 8 single, 5 unanswerable. For each kind in that
  order, `random.Random(20261206).sample(ids, n)` over the ids of the kind in the order of `eval/questions.csv`, with one
  generator for the three draws. The answers are shown in question order.
- **Where the grades go.** `eval/grading_sheet.csv`, one row per answer: `correct` is `correct`, `partly correct` or
  `wrong`; `supported` is `1` or `0`; `notes` says why for any grade that is not `correct` or `1`. `eval/rubric.md`
  defines them.
- **What each answer shows.** The question, the reference answer, the agent's answer as it was saved, and every
  passage its searches returned, in the order the searches ran.

Answers in this sheet: q02, q03, q06, q07, q08, q13, q15, q16, q19, q20, q23, q24, q25, q26, q27, q29, q31, q32, q34, q37.

---

## q02 · single

**Question**

> ¿Podemos presentar la declaración aduanera antes de que llegue el contenedor desde China para agilizar el despacho de la mercancía?

**Reference answer**

> Sí. La declaración anticipada se presenta antes de que las mercancías lleguen a zona primaria aduanera, si el declarante posee los documentos o informaciones correspondientes, para avanzar los trámites; solo surte efectos jurídicos cuando se presenten todos los elementos de la obligación tributaria aduanera.

**Agent's answer**

> Sí, es posible presentar la declaración aduanera de manera anticipada antes de que las mercancías lleguen a la zona primaria aduanera, con la finalidad exclusiva de avanzar en los trámites [Ley 168-21, art. 208]. 
>
> Para ello, el declarante debe poseer los documentos o informaciones correspondientes [Ley 168-21, art. 208]. Si la declaración se realiza de forma previa a la presentación del manifiesto de carga, el operador o agente representante debe enlazar el documento de embarque tan pronto se manifieste la carga [Decreto 755-22, art. 154]. No obstante, la Dirección General de Aduanas conserva la facultad de ejercer su control aduanero y de requerir una inspección física o cualquier documento antes del despacho [Ley 168-21, art. 208].

**Passages retrieved** (1 search, 5 passages)

<details>
<summary>Search 1: ¿Podemos presentar la declaración aduanera antes de que llegue el contenedor desde China para agilizar el despacho de la mercancía?</summary>

```text
[Ley 168-21, art. 208] Ley 168-21 de Aduanas — Artículo 208 — Declaración anticipada — part 1 — page 129 — ley-168-21.pdf
Artículo 208.- Declaración anticipada. Es la declaración que se
presenta cuando las mercancías no han llegado a zona primaria aduanera
oao-
y el declarante posee los documentos o informaciones correspondientes,
la cual tiene por finalidad exclusiva el avance de los trámites, la
que sólo tendrá efectos jurídicos cuando se presenten todos los
elementos de la obligación tributaria aduanera.
Párrafo: Les documentos a presentar en la declaración anticipada
pueden ser electrónicos, digitales o por cualquier tipo de data a los
cuales no se les negarán efectos jurídicos, validez o fuerza
obligatoria, por la sola razón de que están en dicha forma o en razón
de no haber sido presentados en su forma original, siempre y cuando
cumplan con todos los requisitos de la ley y normas aplicables. No
obstante, en modo alguno esto invalida que la Dirección General de
Aduanas ejerza su control aduanero, requiera inspección física o
cualquier documento antes del despacho.

[Decreto 755-22, art. 208] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 208 — Esta declaración podrá amparar uno o más envios — part 1 — page 96 — decreto-755-22.pdf
ARTÍCULO 208. Esta declaración podrá amparar uno o más envios. Asimismo, podrá presentarse
con anticipación a la llegada del medio de transporte al aeropuerto o, a más tardar, dentro de un
plazo máximo de cinco (5) días hábiles a partir del ingreso de los envíos expresos al territorio
nacional. En caso contrario, los envíos deberán desaduanizarse cumpliendo con el procedimiento
general de despacho.

[Ley 168-21, art. 207] Ley 168-21 de Aduanas — Artículo 207 — Forma de declaración — part 1 — page 129 — ley-168-21.pdf
Artículo 207.- Forma de declaración. En todas las destinaciones
aduaneras, la declaración de las mercancías puede efectuarse de manera -v¿S
anticipada (antes de la llegada de las mismas), concurrentemente a su
llegada o con posterioridad a la misma en la forma prevista en esta
ley.

[Decreto 755-22, art. 154] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 154 — De la modalidad de declaración anticipada — part 1 — page 74 — decreto-755-22.pdf
ARTÍCULO 154. De la modalidad de declaración anticipada. La modalidad de declaración
anticipada puede ser usada por cualquier empresa. En caso de que el operador o agente
representante realice la declaración anticipada previo a la presentación del manifiesto de carga,
debe enlazar el documento de embarque a la declaración, tan pronto se manifieste la carga,
mediante el procedimiento establecido a tales fines.

[Ley 168-21, art. 199] Ley 168-21 de Aduanas — Artículo 199 — Plazo para declarar — part 1 — page 126 — ley-168-21.pdf
Artículo 199.- Plazo para declarar. Una vez que las mercancías han
arribado en el medio de transporte correspondiente y han sido
presentadas a la autoridad aduanera en el puerto, aeropuerto o paso
fronterizo terrestre, nace para el consignatario, importador o para
quien tenga la libre disposición de las mercancías, la obligación de
iniciar el proceso de despacho, teniendo un plazo de cinco (5) días
para declarar.
Párrafo: Excepcionalmente, a solicitud del declarante, y por razones
que Aduanas considere validas, ésta última podrá prorrogar el plazo
:c
fijado para la presentación de la declaración de las mercancías. yyC
```

</details>

---

## q03 · multi

**Question**

> Si Aduanas considera que el valor declarado de nuestros maniquíes o mobiliario comercial es demasiado bajo, ¿puede aumentarlo? ¿Qué documentación podemos presentar para justificar el precio original de compra?

**Reference answer**

> Sí: Aduanas puede corregir la declaración y ajustar al alza el valor si la verificación física demuestra que el valor declarado es incorrecto, sin perjuicio de las sanciones que correspondan. En una fiscalización pueden aportarse facturas comerciales, transferencias bancarias, documentos de embarque, contratos de compraventa, correos con el proveedor, listas de empaque, notas de crédito, órdenes de compra y cotizaciones. Los documentos no cubren: la lista específica de pruebas aceptadas para justificar el precio durante el despacho.

**Agent's answer**

> Sí, Aduanas puede revisar, ajustar o negar el valor declarado si posee dudas sobre este, pero para ello debe iniciar obligatoriamente el procedimiento de duda razonable en el marco de la fiscalización [Decreto 755-22, art. 65]. Asimismo, la base imponible para los impuestos ad valorem se determina conforme a los métodos del Acuerdo del Valor de la OMC [Ley 168-21, art. 80].
>
> Para justificar el precio, los documentos relacionados con la operación de compraventa internacional, el transporte, el origen y aquellos que ayuden a identificar las características de la mercancía forman parte del sustento documental de la declaración [Decreto 755-22, art. 156]. Si los órganos fiscalizadores constatan discrepancias o solicitan información adicional ante un hallazgo, se otorga un plazo de diez (10) días hábiles (prorrogable por causa justificada por hasta diez días adicionales) para aportar las pruebas requeridas [Decreto 755-22, art. 55].
>
> No cubierto por los documentos: la lista taxativa específica de documentos contables o comerciales admitidos en el trámite de duda razonable. Consulte a su agente de aduanas.

**Passages retrieved** (2 searches, 10 passages)

<details>
<summary>Search 1: Si Aduanas considera que el valor declarado de nuestros maniquíes o mobiliario comercial es demasiado bajo, ¿puede aumentarlo? ¿Qué documentación podemos presentar para justificar el precio original de compra?</summary>

```text
[Decreto 755-22, art. 65] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 65 — Dudas y hallazgos sobre el valor detectado en el curso de una fiscalización aduanera — part 1 — page 32 — decreto-755-22.pdf
ARTÍCULO 65. Dudas y hallazgos sobre el valor detectado en el curso de una fiscalización
aduanera. Si en el marco del desarrollo de un procedimiento de fiscalización los órganos
fiscalizadores poseen dudas sobre el valor declarado, deberán iniciar el procedimiento de duda
razonable instaurado a tales efectos, el cual constituye un presupuesto procesal necesario para
revisar, ajustar o negar el valor de transacción.

[Decreto 755-22, art. 165] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 165 — Procedimiento, requisitos y plazo para solicitar la sustitución — part 1 — page 81 — decreto-755-22.pdf
ARTÍCULO 165. Procedimiento, requisitos y plazo para solicitar la sustitución. Cuando las
mercancías no estén eonformes con el contrato de compraventa, el consignatario tendrá cuarenta
y cinco (45) días calendario, a partir del levante de estas, para informar a la Administración
aduanera correspondiente esta circunstancia y solicitar acogerse al procedimiento de sustitución.
Esta solicitud de sustitución deberá contener los siguientes datos, documentos e informaeiones:
1) Especificación de los vicios ocultos que presentan las mereancias o las razones por las que
estas no están conforme con el contrato de compraventa internacional, con inclusión de los
argumentos, imágenes, documentos, peritajes, especificaciones técnicas correspondientes que
soporten la no conformidad, intercambios de correos con el proveedor y carta del proveedor
que garantice la sustitución o que admita la no confonnidad de las mercancías.
2) Descripción detallada de las mereancias importadas y de las mercancías que las sustituirán,
con las informaciones y características que permitan su identificación e individualización, tales
como marcas, numeraciones, series, modelos o datos similares.
rm

[Ley 168-21, art. 316] Ley 168-21 de Aduanas — Artículo 316 — Valor aduanero — part 1 — page 178 — ley-168-21.pdf
Artículo 316.- Valor aduanero. En la guía aérea de envíos de entrega
rápida de la empresa de servicios de entrega rápida, el embarcador o
consignante deberá declarar el contenido y valor en Aduanas del envío,
los cuales pueden ser aceptados por la Aduana para efecto de comprobar
la correcta categoría donde fuera relevante y para el cálculo o
exención de derechos e impuestos.
Párrafo: En caso de no admitirse o no existir la factura, se aplicarán
las disposiciones del reglamento sobre valoración de las mercancías.

[Ley 168-21, art. 45] Ley 168-21 de Aduanas — Artículo 45 — Garantía — part 1 — page 55 — ley-168-21.pdf
Artículo 45.- Garantía. El monto de la fianza o garantía exigible para
ser agente de Aduanas será el equivalente, en caso de persona física,
por un monto de cinco millones de pesos dominicanos (RD$5,000,000),
en caso de persona jurídica, será por un monto de diez millones de
pesos dominicanos (RD$10,000,000) , los cuales serán ajustados
anualmente por inflación conforme el índice de Precios al Consumidor
(IPC).

[Ley 168-21, art. 80] Ley 168-21 de Aduanas — Artículo 80 — Base imponible y su determinación — part 1 — page 74 — ley-168-21.pdf
Artículo 80.- Base imponible y su determinación. La base imponible en i
la determinación de los tributos aduaneros será la que disponga la C
legislación nacional.
r'C
Párrafo I: Para los impuestos ad valorem se determinará conforme a los
métodos establecidos en el Artículo VII sobre el Acuerdo del Valor de
la OMC, así como los elementos cuantitativos previstos en la
legislación nacional.
Lfb)
Párrafo II: Para el cálculo de la base imponible, los valores
expresados en moneda extranjera serán convertidos a moneda nacional,
al tipo de cambio oficial de venta determinado por el Banco Central
de la República Dominicana, de acuerdo a información del mercado
cambiario vigente a la fecha en que surja el hecho generador previsto
en la ley.
```

</details>

<details>
<summary>Search 2: valor en aduana duda razonable documentos justificativos precio</summary>

```text
[Decreto 755-22, art. 65] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 65 — Dudas y hallazgos sobre el valor detectado en el curso de una fiscalización aduanera — part 1 — page 32 — decreto-755-22.pdf
ARTÍCULO 65. Dudas y hallazgos sobre el valor detectado en el curso de una fiscalización
aduanera. Si en el marco del desarrollo de un procedimiento de fiscalización los órganos
fiscalizadores poseen dudas sobre el valor declarado, deberán iniciar el procedimiento de duda
razonable instaurado a tales efectos, el cual constituye un presupuesto procesal necesario para
revisar, ajustar o negar el valor de transacción.

[Ley 168-21, art. 229] Ley 168-21 de Aduanas — Artículo 229 — Verificación, aforo o inspección documental — part 1 — page 140 — ley-168-21.pdf
Artículo 229.- Verificación, aforo o inspección documental. La
revisión documental consistirá en el análisis, por parte del
funcionario autorizado, de la información declarada y su cotejo con
los documentos que sustentan la declaración de mercancías y demás
informaciones que se soliciten al declarante o su representante y que
consten en los archivos o base de datos del servicio aduanero.
Se deberá revisar la información contenida en la declaración, en ^^~~
relación con los siguientes aspectos:
<y
1) Régimen aduanero seleccionado;
2) Datos de los operadores económicos registrados en dicha
declaración: Importador, exportador, agente de Aduana y transportista,
cuando corresponda;
3) Descripción de la mercancía solicitada a despacho;
4) Clasificación arancelaria de la mercancía;
<-W
5) Valoración de la mercancía;
6) Comprobación del origen de la mercancía;
7) Valor flete y seguro;
8) Liquidación de los derechos y gravámenes aplicables, multas y
recargos, o de los que pudieran estar exentas; y,
9) Cualquier otra que disponga esta ley y su reglamento.

[Decreto 755-22, art. 83] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 83 — part 1 — page 37 — decreto-755-22.pdf
ARTÍCULO 83. El levante de las mercancías será admisible previa rendición de garantía cuando
se trate de aspectos relacionados a la determinación de la obligación tributaria aduanera. Dentro
de las causas que justifican la exigibilidad de una garantía como condición para el levante de las
mercancías, están las siguientes:
1) Cuando sea necesario demorar la determinación del valor, la clasificación arancelaria, el origen
o falte la presentación de documentos esenciales para el despacho aduanero.
2) Cuando exista diferencia de tributos entre lo declarado por el sujeto pasivo y lo verificado por
la Aduana y, como consecuencia, el sujeto pasivo impugne o recurra la liquidación o
determinación efectuada por la Aduana.
3) Cuando el sujeto pasivo se acoja a la modalidad de declaración supeditada.
4) Cuando el sujeto pasivo se acoja a la modalidad de declaración incompleta.
5) Cuando la Aduana condicione el levante a la realización de un análisis de laboratorio.
6) Cuando esté pendiente de definir la aplicación de un crédito, devolución, suspensión o
diferimiento de impuestos a aplicar al momento de la importación.
7) Cuando existan indicios de la posible comisión de una falta y se inicie un procedimiento
administrativo sancionador, siempre y cuando la eventual falta de la cual se tiene indicio no
produzca en el procedimiento de despacho un vicio cuya subsanación se requiera para
proseguirlo.
ííáí^
8) Operaciones de tránsito interno y tránsito internacional cuando este último se produzca por una
zona primaria distinta a la de la llegada.
9) Cuando sea necesario aplazar la aplicación de cuotas o contingentes arancelarios, únicamente
para el aspecto arancelario.
PÁRRAFO. La ejecución de la garantía prestada se llevará a cabo al configurarse y concurrir uno
de los supuestos de hecho previstos en la Ley de Aduanas y en este Reglamento, cuyo inicio de
ejecución será notificado por la Aduana al sujeto pasivo de la obligación tributaria aduanera, y se
realizará de conformidad con el procedimiento establecido en cada caso de la legislación aplicable
en función de la garantía que se preste.

[Decreto 755-22, art. 55] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 55 — Solicitud de documentos adicionales — part 1 — page 26 — decreto-755-22.pdf
ARTÍCULO 55. Solicitud de documentos adicionales. De ser necesario, espeeialmente en
aquellos casos donde se ha eonstatado alguna incidencia, hallazgo o indicios de irregularidades,
discrepancias e inexactitudes, el ofieial de fisealizaeión encargado de la fisealizaeión podrá
solieitar informaeión y documentos adicionales a la persona física, empresa o sociedad eomercial
fiscalizada, a un tercero vineulado o a otro ente u órgano administrativo, otorgándole un plazo de
diez días (10) hábiles a tales fines.
PÁRRAFO I. Este plazo podrá ser prorrogado hasta máximo diez (10) días hábiles, previa
solicitud motivada y justificada por el sujeto fiscalizado. Entre los motivos que pudieran justificar
la extensión del plazo se encuentran:
1) La existencia comprobada de un easo fortuito o de fuerza mayor que haya retrasado la
recolección y aporte de pruebas.
2) La existencia comprobada de documentos esenciales para la defensa en manos de terceros y
que le hayan sido requeridos en tiempo oportuno.
3) La existencia comprobada de un gran volumen de documentos en idioma extranjero que
requieran de su traducción por intérprete aereditado por el Consejo del Poder Judieial.
PÁRRAFO II. En los casos de regímenes aduaneros especiales y clasificación arancelaria en que
sea necesario realizar pruebas de laboratorios, dicho plazo podrá ser extendido atendiendo a la
naturaleza de los insumos y materias primas involucradas, en cuyo caso el plazo no será mayor a
treinta (30) dias hábiles.
PÁRRAFO III. Cuando se trate de una fiscalización o investigación en materia de origen, el plazo
será de noventa (90) dias hábiles, tomando en cuenta la disponibilidad de tiempo para viajar y ser
recibidos en la empresa o la industria sujeta al proceso de investigación de origen.

[Decreto 755-22, art. 156] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 156 — part 1 — page 74 — decreto-755-22.pdf
ARTÍCULO 156. Los documentos a que hace referencia el numeral 5 del artículo 204 de la Ley
núm. 168-21 son los relacionados a la operación de compraventa internacional, al transporte de la
íím.
mercancía, al origen, a su inocuidad, a aspectos relativos a obstáculos técnicos al comercio e
información que ayude a clasificar o identificar técnicamente las características de las mercancías.
```

</details>

---

## q06 · multi

**Question**

> Si Aduanas inspecciona un contenedor y encuentra 120 maniquíes cuando solamente se declararon 100, ¿podemos rectificar la declaración o esto constituye automáticamente una infracción aduanera?

**Reference answer**

> En una inspección no intrusiva o invasiva se permite la rectificación sin sanciones si se comprueba la buena fe y se cumple el procedimiento y plazo reglamentarios. Si una inspección física detecta mercancías de más, corresponde una multa del doble de los impuestos dejados de pagar, salvo las justificaciones legales aplicables a mercancías descargadas de más.

**Agent's answer**

> No cubierto por los documentos: Si el hallazgo de mercancía de más durante una inspección física o aforo en zona primaria constituye automáticamente una infracción aduanera, o si procede la rectificación en ese momento específico (los procedimientos de rectificación regulados contemplan los casos constatados en almacén tras el levante o mediante inspección no intrusiva). Consulte a su agente de aduanas.

**Passages retrieved** (2 searches, 10 passages)

<details>
<summary>Search 1: Si Aduanas inspecciona un contenedor y encuentra 120 maniquíes cuando solamente se declararon 100, ¿podemos rectificar la declaración o esto constituye automáticamente una infracción aduanera?</summary>

```text
[Decreto 755-22, art. 163] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 163 — part 1 — page 80 — decreto-755-22.pdf
ARTICULO 163. Plazos, requisitos y procedimientos para ampararse en el procedimiento
de rectificación de la declaración aduanera por mercancías de más o de menos. El declarante
tendrá un plazo de cinco (5) días hábiles a partir del levante de las mercancías para comunicar a la
Administración aduanera correspondiente la constatación de mercancías de más o de menos,
debiendo aportar los elementos probatorios documentales que Justifiquen su solicitud.
PÁRRAFO I. Los documentos que deberá aportar el interesado son;
1) Reporte de inventario.
2) Comunicación del proveedor o vendedor donde haga constar el envío de mercancías de más o
de menos.
3) Imágenes, en foto o video, de las mercancías en exceso y del proceso de desembalaje de las
mercancías, entre otros elementos probatorios a ser solicitados por la Administración aduanera
para comprobar lo solicitado.
PARRAFO 11. La Administración aduanera designará una comisión y coordinará una visita a las
instalaciones del solicitante, para constatar y verificar lo solicitado, en cuyo caso el consignatario
estará obligado al pago de las tasas por servicio brindado como resultado del proceso de traslado
a sus instalaciones y verificación de las mercancías.
PÁRRAFO III. De comprobarse lo solicitado, la Administración aduanera levantará un acta de
mercancías faltantes o en exceso, lo que equivaldrá a un resultado de inspección. En caso de que
se trate de mercancías en exceso, se podrá admitir la rectificación de la declaración, para proceder
con el pago de los derechos e impuestos que correspondieren al momento de su importación, o
para su reembarque al proveedor. Si se trata de un faltante, la Administración aduanera autorizará
la rectificación de la declaración, procederá a preparar un informe detallado con las justificaciones
de corrección e instrumentará la solicitud de un crédito por concepto de derechos e impuestos para
una futura importación de este faltante, en cuyo caso esta importación deberá realizarse dentro del
plazo de seis (6) meses. Vencido dicho plazo, el crédito quedará sin efecto.
rm

[Decreto 755-22, art. 162] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 162 — De las causales de rectificación a la declaración aduanera — part 1 — page 79 — decreto-755-22.pdf
ARTÍCULO 162. De las causales de rectificación a la declaración aduanera. Se podrá admitir
la rectificación de la declaración al amparo de lo establecido en la ley en los siguientes casos:
1) Cuando las mercancías hayan sido despachadas sin reconocimiento físico o a través de
inspección no intrusiva, y el declarante constate en su almacén o instalaciones, que recibió
mercancías de más o de menos de las consignadas en la factura comercial y declaradas.
2) Cuando las mercancías hayan sido despachadas sin reconocimiento fisieo o a través de
inspección no intrusiva y el declarante constate que no se encuentren conformes a las
condiciones pactadas en el contrato de compraventa intemacional de mercancías, o habiendo
sido objeto de reconocimiento físico, el consignatario detecte vicios ocultos o defectos en las
mercancías importadas imposibles de ser constatados en el proceso de aforo de mercancías y
que las hagan no conformes con el contrato de compraventa.
3) Cuando las mercancías resulten averiadas de conformidad con la ley y estas averías no se hayan
podido detectar en el proceso de reconocimiento físico de mercancías, o que las mercancías no
hayan sido objeto de dicho reconocimiento, siempre que se pueda comprobar que la avería se
produjo previo al levante.
4) Error en la descripción de la mercancía y en la apreciación de su marcado de origen que sea
relevante para su nacionalización, a solicitud del interesado.
5) Datos e información para rectificar cuando en zona primaria aduanera no se haya podido
realizar una inspección física exhaustiva, por tratarse de las características particulares de las
mercancías de las que se trate, ya sea carga sobredimensionada, que implique riesgo en su
manipulación para ser extraída total o parcialmente del contenedor o unidad de transporte de
que se trate.
6) Cuando se el importador o su representante debidamente autorizado haya detectado una
incorrecta clasificación arancelaria u origen posterior al levante, y no se haya podido detectar
en el proceso de reconocimiento físico de mercancías, o que las mercancías no hayan sido
objeto de dicho reconocimiento, siempre que, por la propia iniciativa del importador,
rm
consignatario o su representante debidamente autorizado, se haga del conocimiento a la DGA
el error objeto de rectificación.

[Ley 168-21, art. 170] Ley 168-21 de Aduanas — Artículo 170 — Rectificación del manifiesto de carga — part 1 — page 111 — ley-168-21.pdf
Artículo 170.- Rectificación del manifiesto de carga. Presentadas y\
aceptadas las justificaciones de los bultos de más o de menos, la
autoridad aduanera, sin perjuicio de las eximentes de responsabilidad
previstas en esta ley, a más tardar dentro del día hábil siguiente,
resolverá y ordenará las rectificaciones en el manifiesto de carga o
el medio que haga sus veces, en la forma siguiente:
1) Rebajando del manifiesto de carga los faltantes debidamente
justificados;
2) Si acepta las justificaciones, confirma las cantidades recibidas
para efecto de ser agregadas al manifiesto de carga. Si el faltante es
total, cancelará el documento de transporte dentro del respectivo
manifiesto; y,
3) Los sobrantes justificados podrán ser despachados a cualquiera de
los regímenes u operaciones aduaneras por sus consignatarios. En este
caso, el plazo del depósito temporal en zona primaria se computará a
partir de la fecha en que se ordene la rectificación para la adición
de los sobrantes.
Párrafo I: Para los efectos de este artículo, la justificación
correspondiente deberá ser emitida por el representante autorizado del
transportista en el puerto de embarque, mediante documento otorgado
ante notario público del lugar. '-^
Párrafo II: En caso de que no se justifiquen los sobrantes, los bultos
de más se considerarán en abandono y serán objeto de decomiso por la
autoridad aduanera para ser sometidas al proceso de subasta.
Párrafo III: Cuando el transportista no pueda justificar ninguna de
las situaciones anteriores, incurrirá en las faltas correspondientes,
sin perjuicio de la responsabilidad por los delitos o las faltas
previstas en esta ley o de las causas eximentes de responsabilidad.

[Decreto 755-22, art. 120] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 120 — Corrección del manifiesto después de la llegada del medio de transporte — part 1 — page 52 — decreto-755-22.pdf
ARTÍCULO 120. Corrección del manifiesto después de la llegada del medio de transporte.
Dentro de un plazo que no exceda los diez (10) días calendario, contados a partir de la llegada del
medio de transporte o recepción legal, el transportista podrá solicitar correcciones al manifiesto de
carga, por errores cometidos involuntariamente sin intención de fraude y siempre que la corrección
se produzca antes de que el oficial de Aduanas detecte dichos errores, en los casos siguientes:
1) Correcciones relacionadas con el consignatario, tales como rectificaciones del documento de
identidad, de la dirección, del Registro Nacional del Contribuyente (RNC) o del domicilio.
Siempre que estas enmiendas se traten de errores materiales, que no impliquen, bajo ningún
concepto, un cambio del consignatario que figure en el documento de embarque original, salvo
en los casos de despacho expreso de envíos o que se trate de correcciones del consignatario las
cuales se deriven de un error material, para lo cual deben sustentar que se trata de un error a
satisfacción de la Aduana y corregir el contrato de transporte original.
2) Correcciones relacionadas con el contenedor o equipo especial de que se trate, tales como tipo
de contenedor, tamaño de contenedor, corrección de número de sello y cambio o sustitución
de sello.
3) Correeciones relaeionadas eon la carga, tales como descripción general de la carga, cantidad
de bultos, exeedentes de mercancías o bultos de más, faltantes de mercancías o bultos de
menos.
4) Correcciones relacionadas a vehículos de motor, tales eomo agregado de vehículo, cancelación
o exclusión de vehículo no embarcado, número de chasis, marca, modelo, año, capacidad
motriz, tipo de propulsión, color y corrección de descripción.
5) Correcciones relacionadas al documento de embarque, tales como agregados de documento de
embarque, tipo de carga, tránsito internacional, unidades de transportes vaeías.
PÁRRAFO. Mediante norma general se podrán identificar otros tipos de correeeiones, así como
se establecerá el proeedimiento, los requisitos y las documentaciones que sirvan de sustento para
su debida ponderación.

[Ley 168-21, art. 219] Ley 168-21 de Aduanas — Artículo 219 — Corrección — part 1 — page 134 — ley-168-21.pdf
Artículo 219.- Corrección. El operador aduanero podrá solicitar \
correcciones a la declaración previa a la verificación (aforo) de las
mercancías. En todo caso, la Aduana tendrá la facultad de aceptar o
rechazar la solicitud de corrección a la luz de los hechos
verificados.
Párrafo: Se permitirá la corrección siempre y cuando:
1) Se compruebe que no hubo ilícito aduanero. El reglamento a esta ley
establecerá el procedimiento para la corrección de la declaración
aduanera.
2) Cuando sin intención fraudulenta, el transportista presente o
corrija el manifiesto de conformidad con esta ley y los datos
contenidos en el mismo afecten la declaración de exportación, en cuyo
caso el plazo para permitir esta corrección será, a más tardar,
cuarenta y ocho (48) horas contados a partir de la corrección del| \
manifiesto.
3) En los casos establecidos de los despachos de exportación parciales
o fraccionados que no completen la totalidad de mercancías declaradas.
```

</details>

<details>
<summary>Search 2: declaracion aduanera mercancias de mas aforo inspeccion rectificacion infraccion</summary>

```text
[Decreto 755-22, art. 163] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 163 — part 1 — page 80 — decreto-755-22.pdf
ARTICULO 163. Plazos, requisitos y procedimientos para ampararse en el procedimiento
de rectificación de la declaración aduanera por mercancías de más o de menos. El declarante
tendrá un plazo de cinco (5) días hábiles a partir del levante de las mercancías para comunicar a la
Administración aduanera correspondiente la constatación de mercancías de más o de menos,
debiendo aportar los elementos probatorios documentales que Justifiquen su solicitud.
PÁRRAFO I. Los documentos que deberá aportar el interesado son;
1) Reporte de inventario.
2) Comunicación del proveedor o vendedor donde haga constar el envío de mercancías de más o
de menos.
3) Imágenes, en foto o video, de las mercancías en exceso y del proceso de desembalaje de las
mercancías, entre otros elementos probatorios a ser solicitados por la Administración aduanera
para comprobar lo solicitado.
PARRAFO 11. La Administración aduanera designará una comisión y coordinará una visita a las
instalaciones del solicitante, para constatar y verificar lo solicitado, en cuyo caso el consignatario
estará obligado al pago de las tasas por servicio brindado como resultado del proceso de traslado
a sus instalaciones y verificación de las mercancías.
PÁRRAFO III. De comprobarse lo solicitado, la Administración aduanera levantará un acta de
mercancías faltantes o en exceso, lo que equivaldrá a un resultado de inspección. En caso de que
se trate de mercancías en exceso, se podrá admitir la rectificación de la declaración, para proceder
con el pago de los derechos e impuestos que correspondieren al momento de su importación, o
para su reembarque al proveedor. Si se trata de un faltante, la Administración aduanera autorizará
la rectificación de la declaración, procederá a preparar un informe detallado con las justificaciones
de corrección e instrumentará la solicitud de un crédito por concepto de derechos e impuestos para
una futura importación de este faltante, en cuyo caso esta importación deberá realizarse dentro del
plazo de seis (6) meses. Vencido dicho plazo, el crédito quedará sin efecto.
rm

[Decreto 755-22, art. 162] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 162 — De las causales de rectificación a la declaración aduanera — part 1 — page 79 — decreto-755-22.pdf
ARTÍCULO 162. De las causales de rectificación a la declaración aduanera. Se podrá admitir
la rectificación de la declaración al amparo de lo establecido en la ley en los siguientes casos:
1) Cuando las mercancías hayan sido despachadas sin reconocimiento físico o a través de
inspección no intrusiva, y el declarante constate en su almacén o instalaciones, que recibió
mercancías de más o de menos de las consignadas en la factura comercial y declaradas.
2) Cuando las mercancías hayan sido despachadas sin reconocimiento fisieo o a través de
inspección no intrusiva y el declarante constate que no se encuentren conformes a las
condiciones pactadas en el contrato de compraventa intemacional de mercancías, o habiendo
sido objeto de reconocimiento físico, el consignatario detecte vicios ocultos o defectos en las
mercancías importadas imposibles de ser constatados en el proceso de aforo de mercancías y
que las hagan no conformes con el contrato de compraventa.
3) Cuando las mercancías resulten averiadas de conformidad con la ley y estas averías no se hayan
podido detectar en el proceso de reconocimiento físico de mercancías, o que las mercancías no
hayan sido objeto de dicho reconocimiento, siempre que se pueda comprobar que la avería se
produjo previo al levante.
4) Error en la descripción de la mercancía y en la apreciación de su marcado de origen que sea
relevante para su nacionalización, a solicitud del interesado.
5) Datos e información para rectificar cuando en zona primaria aduanera no se haya podido
realizar una inspección física exhaustiva, por tratarse de las características particulares de las
mercancías de las que se trate, ya sea carga sobredimensionada, que implique riesgo en su
manipulación para ser extraída total o parcialmente del contenedor o unidad de transporte de
que se trate.
6) Cuando se el importador o su representante debidamente autorizado haya detectado una
incorrecta clasificación arancelaria u origen posterior al levante, y no se haya podido detectar
en el proceso de reconocimiento físico de mercancías, o que las mercancías no hayan sido
objeto de dicho reconocimiento, siempre que, por la propia iniciativa del importador,
rm
consignatario o su representante debidamente autorizado, se haga del conocimiento a la DGA
el error objeto de rectificación.

[Ley 168-21, art. 90] Ley 168-21 de Aduanas — Artículo 90 — Verificación aforo o inspección de las mercancías — part 1 — page 78 — ley-168-21.pdf
Artículo 90.- Verificación aforo o inspección de las mercancías. Aforo
es la operación aduanera mediante la cual el servicio de Aduanas, a
través de funcionarios expresamente designados, revisa la declaración
y los documentos que la avalan e inspeccionan o examinan físicamente
la mercancía, cuando esto último proceda, para establecer si su
descripción, clasificación arancelaria, valoración y demás aspectos
referidos a los elementos que conforman la obligación tributaria
aduanera corresponden a lo declarado, con la finalidad de concluir con
la cuantificación (liquidación) de dicha obligación.
Párrafo I: En el caso de que Aduanas requiera la verificación o
Lr&
reconocimiento de las mercancías deberá citar dentro de un plazo
razonable al importador o consignatario o al exportador para que
asistan personalmente o por medio de apoderado a dicho reconocimiento.
Párrafo II: El servicio de Aduanas procurará efectuar el
reconocimiento juntamente con las demás autoridades para aduaneras y
en forma expedita, para lo cual podrá no haber inspección física
exhaustiva. Tendrán prioridad en la inspección los animales vivos, la;
mercancías perecederas, así como los envíos urgentes y de socorro.
V*

[Ley 168-21, art. 220] Ley 168-21 de Aduanas — Artículo 220 — Rectificación de la declaración — part 1 — page 135 — ley-168-21.pdf
Artículo 220.- Rectificación de la declaración. Se permitirá la
solicitud de rectificación de la declaración de las mercancías que
hayan sido despachadas según la selectividad del sistema de análisis
de riesgo, observando las eximentes de responsabilidad previstas en
esta ley.
9)
Párrafo: El reglamento a esta ley establecerá las causales, plazos y
el procedimiento para la rectificación de la declaración aduanera.

[Ley 168-21, art. 229] Ley 168-21 de Aduanas — Artículo 229 — Verificación, aforo o inspección documental — part 1 — page 140 — ley-168-21.pdf
Artículo 229.- Verificación, aforo o inspección documental. La
revisión documental consistirá en el análisis, por parte del
funcionario autorizado, de la información declarada y su cotejo con
los documentos que sustentan la declaración de mercancías y demás
informaciones que se soliciten al declarante o su representante y que
consten en los archivos o base de datos del servicio aduanero.
Se deberá revisar la información contenida en la declaración, en ^^~~
relación con los siguientes aspectos:
<y
1) Régimen aduanero seleccionado;
2) Datos de los operadores económicos registrados en dicha
declaración: Importador, exportador, agente de Aduana y transportista,
cuando corresponda;
3) Descripción de la mercancía solicitada a despacho;
4) Clasificación arancelaria de la mercancía;
<-W
5) Valoración de la mercancía;
6) Comprobación del origen de la mercancía;
7) Valor flete y seguro;
8) Liquidación de los derechos y gravámenes aplicables, multas y
recargos, o de los que pudieran estar exentas; y,
9) Cualquier otra que disponga esta ley y su reglamento.
```

</details>

---

## q07 · multi

**Question**

> Si detectamos un error en la clasificación arancelaria o en el valor declarado después de presentar la declaración aduanera, ¿en qué circunstancias podemos rectificarla, qué plazos tenemos y qué cambia si Aduanas ya ha iniciado una inspección?

**Reference answer**

> Antes del aforo se puede solicitar la corrección si no hubo ilícito aduanero; Aduanas puede aceptarla o rechazarla. Después del levante puede admitirse la rectificación de una clasificación incorrecta no detectada en el reconocimiento físico si el importador informa por iniciativa propia, pero la exención no procede si la DGA ya inició una fiscalización o acción de control. Los documentos no cubren: un plazo en días para rectificar errores de clasificación o valor después del levante ni una causal específica de rectificación del valor en ese supuesto.

**Agent's answer**

> **Circunstancias y plazos:**
> * **Antes del aforo (reconocimiento físico):** El operador aduanero puede solicitar una corrección de la declaración siempre que se compruebe que no hubo ilícito aduanero y que se trate de errores involuntarios [Ley 168-21, art. 219; Decreto 755-22, art. 159].
> * **Después del levante:** Se admite la rectificación si el importador o su representante detecta una incorrecta clasificación arancelaria u origen posterior al levante que no se haya podido constatar durante el reconocimiento físico (o si la mercancía no fue objeto de este), siempre que se ponga en conocimiento de la Dirección General de Aduanas (DGA) por iniciativa propia [Decreto 755-22, art. 162]. Los documentos determinan los plazos específicos para otras incidencias posteriores al levante (como 5 días hábiles para mercancías de más/menos o averías, y 45 días calendario para sustituciones por vicios ocultos), pero el Reglamento no fija un número expreso de días para informar la clasificación arancelaria posterior al levante, más allá de exigir que se haga por propia iniciativa ante la DGA [Decreto 755-22, art. 162, art. 163, art. 165, art. 168].
>
> No cubierto por los documentos: El plazo exacto en días para notificar el error de clasificación arancelaria tras el levante cuando se actúa por iniciativa propia, así como el efecto específico de que Aduanas ya haya iniciado una inspección sobre dicha rectificación. Consulte a su agente de aduanas.

**Passages retrieved** (3 searches, 15 passages)

<details>
<summary>Search 1: Si detectamos un error en la clasificación arancelaria o en el valor declarado después de presentar la declaración aduanera, ¿en qué circunstancias podemos rectificarla, qué plazos tenemos y qué cambia si Aduanas ya ha iniciado una inspección?</summary>

```text
[Decreto 755-22, art. 162] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 162 — De las causales de rectificación a la declaración aduanera — part 1 — page 79 — decreto-755-22.pdf
ARTÍCULO 162. De las causales de rectificación a la declaración aduanera. Se podrá admitir
la rectificación de la declaración al amparo de lo establecido en la ley en los siguientes casos:
1) Cuando las mercancías hayan sido despachadas sin reconocimiento físico o a través de
inspección no intrusiva, y el declarante constate en su almacén o instalaciones, que recibió
mercancías de más o de menos de las consignadas en la factura comercial y declaradas.
2) Cuando las mercancías hayan sido despachadas sin reconocimiento fisieo o a través de
inspección no intrusiva y el declarante constate que no se encuentren conformes a las
condiciones pactadas en el contrato de compraventa intemacional de mercancías, o habiendo
sido objeto de reconocimiento físico, el consignatario detecte vicios ocultos o defectos en las
mercancías importadas imposibles de ser constatados en el proceso de aforo de mercancías y
que las hagan no conformes con el contrato de compraventa.
3) Cuando las mercancías resulten averiadas de conformidad con la ley y estas averías no se hayan
podido detectar en el proceso de reconocimiento físico de mercancías, o que las mercancías no
hayan sido objeto de dicho reconocimiento, siempre que se pueda comprobar que la avería se
produjo previo al levante.
4) Error en la descripción de la mercancía y en la apreciación de su marcado de origen que sea
relevante para su nacionalización, a solicitud del interesado.
5) Datos e información para rectificar cuando en zona primaria aduanera no se haya podido
realizar una inspección física exhaustiva, por tratarse de las características particulares de las
mercancías de las que se trate, ya sea carga sobredimensionada, que implique riesgo en su
manipulación para ser extraída total o parcialmente del contenedor o unidad de transporte de
que se trate.
6) Cuando se el importador o su representante debidamente autorizado haya detectado una
incorrecta clasificación arancelaria u origen posterior al levante, y no se haya podido detectar
en el proceso de reconocimiento físico de mercancías, o que las mercancías no hayan sido
objeto de dicho reconocimiento, siempre que, por la propia iniciativa del importador,
rm
consignatario o su representante debidamente autorizado, se haga del conocimiento a la DGA
el error objeto de rectificación.

[Ley 168-21, art. 220] Ley 168-21 de Aduanas — Artículo 220 — Rectificación de la declaración — part 1 — page 135 — ley-168-21.pdf
Artículo 220.- Rectificación de la declaración. Se permitirá la
solicitud de rectificación de la declaración de las mercancías que
hayan sido despachadas según la selectividad del sistema de análisis
de riesgo, observando las eximentes de responsabilidad previstas en
esta ley.
9)
Párrafo: El reglamento a esta ley establecerá las causales, plazos y
el procedimiento para la rectificación de la declaración aduanera.

[Ley 168-21, art. 219] Ley 168-21 de Aduanas — Artículo 219 — Corrección — part 1 — page 134 — ley-168-21.pdf
Artículo 219.- Corrección. El operador aduanero podrá solicitar \
correcciones a la declaración previa a la verificación (aforo) de las
mercancías. En todo caso, la Aduana tendrá la facultad de aceptar o
rechazar la solicitud de corrección a la luz de los hechos
verificados.
Párrafo: Se permitirá la corrección siempre y cuando:
1) Se compruebe que no hubo ilícito aduanero. El reglamento a esta ley
establecerá el procedimiento para la corrección de la declaración
aduanera.
2) Cuando sin intención fraudulenta, el transportista presente o
corrija el manifiesto de conformidad con esta ley y los datos
contenidos en el mismo afecten la declaración de exportación, en cuyo
caso el plazo para permitir esta corrección será, a más tardar,
cuarenta y ocho (48) horas contados a partir de la corrección del| \
manifiesto.
3) En los casos establecidos de los despachos de exportación parciales
o fraccionados que no completen la totalidad de mercancías declaradas.

[Decreto 755-22, art. 159] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 159 — De la corrección a la declaración aduanera — part 1 — page 77 — decreto-755-22.pdf
ARTÍCULO 159. De la corrección a la declaración aduanera. El importador, exportador
consignatario o su representante debidamente autorizado podrá solicitar correcciones a la
declaración, previo al inicio del proceso de reconocimiento de la mercancía, ya sea en zona
primaria aduanera o en domicilio comercial del consignatario. La Aduana tendrá la facultad de
aceptar o rechazar dicha solicitud, a la luz de los hechos verificados, siempre que se trate de errores
involuntarios que no traten de ocultar un ilícito aduanero. En tales casos, se absuelve de la sanción
aplicable a las faltas, cuando por la propia iniciativa del declarante se informe oportunamente a la
Aduana y subsane el error.
PÁRRAFO I. El importador, exportador, consignatario o el representante realizará la solicitud de
corrección a la declaración aceptada a trámite a través del sistema hábil, con los documentos
adjuntos que avalen dicha solicitud y con la debida motivación.
PÁRRAFO II. Para los casos en que se requiera una inspección física de la mercancía embarcada
en unidades de transporte cerradas, los precintos manifestados desde el lugar de embarque deben
estar intactos al momento de presentar la solicitud de corrección.
PÁRRAFO III. Para los casos de exportación con manifiesto de carga corregido, la solicitud de
corrección de la declaración de exportación deberá hacerse antes de cuarenta y ocho (48), horas
contadas a partir de la corrección del manifiesto.
íím

[Decreto 755-22, art. 163] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 163 — part 1 — page 80 — decreto-755-22.pdf
ARTICULO 163. Plazos, requisitos y procedimientos para ampararse en el procedimiento
de rectificación de la declaración aduanera por mercancías de más o de menos. El declarante
tendrá un plazo de cinco (5) días hábiles a partir del levante de las mercancías para comunicar a la
Administración aduanera correspondiente la constatación de mercancías de más o de menos,
debiendo aportar los elementos probatorios documentales que Justifiquen su solicitud.
PÁRRAFO I. Los documentos que deberá aportar el interesado son;
1) Reporte de inventario.
2) Comunicación del proveedor o vendedor donde haga constar el envío de mercancías de más o
de menos.
3) Imágenes, en foto o video, de las mercancías en exceso y del proceso de desembalaje de las
mercancías, entre otros elementos probatorios a ser solicitados por la Administración aduanera
para comprobar lo solicitado.
PARRAFO 11. La Administración aduanera designará una comisión y coordinará una visita a las
instalaciones del solicitante, para constatar y verificar lo solicitado, en cuyo caso el consignatario
estará obligado al pago de las tasas por servicio brindado como resultado del proceso de traslado
a sus instalaciones y verificación de las mercancías.
PÁRRAFO III. De comprobarse lo solicitado, la Administración aduanera levantará un acta de
mercancías faltantes o en exceso, lo que equivaldrá a un resultado de inspección. En caso de que
se trate de mercancías en exceso, se podrá admitir la rectificación de la declaración, para proceder
con el pago de los derechos e impuestos que correspondieren al momento de su importación, o
para su reembarque al proveedor. Si se trata de un faltante, la Administración aduanera autorizará
la rectificación de la declaración, procederá a preparar un informe detallado con las justificaciones
de corrección e instrumentará la solicitud de un crédito por concepto de derechos e impuestos para
una futura importación de este faltante, en cuyo caso esta importación deberá realizarse dentro del
plazo de seis (6) meses. Vencido dicho plazo, el crédito quedará sin efecto.
rm
```

</details>

<details>
<summary>Search 2: plazo rectificacion clasificacion arancelaria valor posterior al levante decreto 755-22</summary>

```text
[Decreto 755-22, art. 162] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 162 — De las causales de rectificación a la declaración aduanera — part 1 — page 79 — decreto-755-22.pdf
ARTÍCULO 162. De las causales de rectificación a la declaración aduanera. Se podrá admitir
la rectificación de la declaración al amparo de lo establecido en la ley en los siguientes casos:
1) Cuando las mercancías hayan sido despachadas sin reconocimiento físico o a través de
inspección no intrusiva, y el declarante constate en su almacén o instalaciones, que recibió
mercancías de más o de menos de las consignadas en la factura comercial y declaradas.
2) Cuando las mercancías hayan sido despachadas sin reconocimiento fisieo o a través de
inspección no intrusiva y el declarante constate que no se encuentren conformes a las
condiciones pactadas en el contrato de compraventa intemacional de mercancías, o habiendo
sido objeto de reconocimiento físico, el consignatario detecte vicios ocultos o defectos en las
mercancías importadas imposibles de ser constatados en el proceso de aforo de mercancías y
que las hagan no conformes con el contrato de compraventa.
3) Cuando las mercancías resulten averiadas de conformidad con la ley y estas averías no se hayan
podido detectar en el proceso de reconocimiento físico de mercancías, o que las mercancías no
hayan sido objeto de dicho reconocimiento, siempre que se pueda comprobar que la avería se
produjo previo al levante.
4) Error en la descripción de la mercancía y en la apreciación de su marcado de origen que sea
relevante para su nacionalización, a solicitud del interesado.
5) Datos e información para rectificar cuando en zona primaria aduanera no se haya podido
realizar una inspección física exhaustiva, por tratarse de las características particulares de las
mercancías de las que se trate, ya sea carga sobredimensionada, que implique riesgo en su
manipulación para ser extraída total o parcialmente del contenedor o unidad de transporte de
que se trate.
6) Cuando se el importador o su representante debidamente autorizado haya detectado una
incorrecta clasificación arancelaria u origen posterior al levante, y no se haya podido detectar
en el proceso de reconocimiento físico de mercancías, o que las mercancías no hayan sido
objeto de dicho reconocimiento, siempre que, por la propia iniciativa del importador,
rm
consignatario o su representante debidamente autorizado, se haga del conocimiento a la DGA
el error objeto de rectificación.

[Decreto 755-22, art. 161] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 161 — Procedimiento para rectificación de la declaración de mercancías que hayan sido despachadas — part 1 — page 78 — decreto-755-22.pdf
ARTÍCULO 161. Procedimiento para rectificación de la declaración de mercancías que
hayan sido despachadas. El consignatario solicita una rectificación de la declaración vía el
sistema hábil, a la Administración aduanera competente por donde se haya realizado el levante de
las mercancías.
PARRAFO I. En el caso de que la rectificación de la declaración aduanera implique una
reliquidación por las diferencias de los derechos e impuestos a las mercancías, se procederá a
ím
notificar en un plazo de diez (10) días hábiles el monto con-espondiente dejado de pagar a la
Administración aduanera.
PÁRRAFO II. En el caso de que la rectificación de la declaración aduanera implique una
reliquidación que genere un reembolso o la aplicación de un crédito para futuras importaciones de
derechos e impuestos, se procederá a preparar un informe detallado con las justificaciones
correspondientes, el cual será ejecutado por el órgano competente de la DGA en un plazo no mayor
de treinta (30) dias hábiles, el cual podrá ser prorrogado por causas justificadas.

[Decreto 755-22, art. 168] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 168 — Solicitud de rectificación por tratarse de mercancías averiadas — part 1 — page 83 — decreto-755-22.pdf
ARTÍCULO 168. Solicitud de rectificación por tratarse de mercancías averiadas. La solicitud
de reetificación por mercancías averiadas deberá realizarse ante la Administraeión aduanera en el
plazo de cinco (5) días hábiles contados a partir de la autorización del levante de estas. En dado
caso, se seguirá el mismo procedimiento establecido en este Reglamento para las mercaneias
averiadas que se detecten en zona primaria. Todos los gastos en que se incurran por concepto del
servicio que brinde la Administración aduanera para confirmar la averia correrán por cuenta del
declarante.

[Decreto 755-22, art. 163] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 163 — part 1 — page 80 — decreto-755-22.pdf
ARTICULO 163. Plazos, requisitos y procedimientos para ampararse en el procedimiento
de rectificación de la declaración aduanera por mercancías de más o de menos. El declarante
tendrá un plazo de cinco (5) días hábiles a partir del levante de las mercancías para comunicar a la
Administración aduanera correspondiente la constatación de mercancías de más o de menos,
debiendo aportar los elementos probatorios documentales que Justifiquen su solicitud.
PÁRRAFO I. Los documentos que deberá aportar el interesado son;
1) Reporte de inventario.
2) Comunicación del proveedor o vendedor donde haga constar el envío de mercancías de más o
de menos.
3) Imágenes, en foto o video, de las mercancías en exceso y del proceso de desembalaje de las
mercancías, entre otros elementos probatorios a ser solicitados por la Administración aduanera
para comprobar lo solicitado.
PARRAFO 11. La Administración aduanera designará una comisión y coordinará una visita a las
instalaciones del solicitante, para constatar y verificar lo solicitado, en cuyo caso el consignatario
estará obligado al pago de las tasas por servicio brindado como resultado del proceso de traslado
a sus instalaciones y verificación de las mercancías.
PÁRRAFO III. De comprobarse lo solicitado, la Administración aduanera levantará un acta de
mercancías faltantes o en exceso, lo que equivaldrá a un resultado de inspección. En caso de que
se trate de mercancías en exceso, se podrá admitir la rectificación de la declaración, para proceder
con el pago de los derechos e impuestos que correspondieren al momento de su importación, o
para su reembarque al proveedor. Si se trata de un faltante, la Administración aduanera autorizará
la rectificación de la declaración, procederá a preparar un informe detallado con las justificaciones
de corrección e instrumentará la solicitud de un crédito por concepto de derechos e impuestos para
una futura importación de este faltante, en cuyo caso esta importación deberá realizarse dentro del
plazo de seis (6) meses. Vencido dicho plazo, el crédito quedará sin efecto.
rm

[Decreto 755-22, art. 74] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 74 — Notificación de la revisión de la determinación — part 1 — page 34 — decreto-755-22.pdf
ARTÍCULO 74. Notificación de la revisión de la determinación. La notificación de la revisión
de la determinación o liquidación se hará por escrito dentro de las veinticuatro (24) horas
laborables de haber sido realizada, pudiendo ser prorrogable dicho plazo por igual periodo de
tiempo. Después de concluida la revisión de la determinación y registrado el resultado de
inspección, esta deberá ser remitida en físico o vía el sistema informático de la DGA, para lo cual,
en el caso de que se envíe vía el sistema, se deberá tener constancia de recepción, hora y fecha en
que fue recibida.
```

</details>

<details>
<summary>Search 3: &quot;origen posterior al levante&quot; rectificacion plazo decreto 755-22</summary>

```text
[Decreto 755-22, art. 162] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 162 — De las causales de rectificación a la declaración aduanera — part 1 — page 79 — decreto-755-22.pdf
ARTÍCULO 162. De las causales de rectificación a la declaración aduanera. Se podrá admitir
la rectificación de la declaración al amparo de lo establecido en la ley en los siguientes casos:
1) Cuando las mercancías hayan sido despachadas sin reconocimiento físico o a través de
inspección no intrusiva, y el declarante constate en su almacén o instalaciones, que recibió
mercancías de más o de menos de las consignadas en la factura comercial y declaradas.
2) Cuando las mercancías hayan sido despachadas sin reconocimiento fisieo o a través de
inspección no intrusiva y el declarante constate que no se encuentren conformes a las
condiciones pactadas en el contrato de compraventa intemacional de mercancías, o habiendo
sido objeto de reconocimiento físico, el consignatario detecte vicios ocultos o defectos en las
mercancías importadas imposibles de ser constatados en el proceso de aforo de mercancías y
que las hagan no conformes con el contrato de compraventa.
3) Cuando las mercancías resulten averiadas de conformidad con la ley y estas averías no se hayan
podido detectar en el proceso de reconocimiento físico de mercancías, o que las mercancías no
hayan sido objeto de dicho reconocimiento, siempre que se pueda comprobar que la avería se
produjo previo al levante.
4) Error en la descripción de la mercancía y en la apreciación de su marcado de origen que sea
relevante para su nacionalización, a solicitud del interesado.
5) Datos e información para rectificar cuando en zona primaria aduanera no se haya podido
realizar una inspección física exhaustiva, por tratarse de las características particulares de las
mercancías de las que se trate, ya sea carga sobredimensionada, que implique riesgo en su
manipulación para ser extraída total o parcialmente del contenedor o unidad de transporte de
que se trate.
6) Cuando se el importador o su representante debidamente autorizado haya detectado una
incorrecta clasificación arancelaria u origen posterior al levante, y no se haya podido detectar
en el proceso de reconocimiento físico de mercancías, o que las mercancías no hayan sido
objeto de dicho reconocimiento, siempre que, por la propia iniciativa del importador,
rm
consignatario o su representante debidamente autorizado, se haga del conocimiento a la DGA
el error objeto de rectificación.

[Decreto 755-22, art. 168] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 168 — Solicitud de rectificación por tratarse de mercancías averiadas — part 1 — page 83 — decreto-755-22.pdf
ARTÍCULO 168. Solicitud de rectificación por tratarse de mercancías averiadas. La solicitud
de reetificación por mercancías averiadas deberá realizarse ante la Administraeión aduanera en el
plazo de cinco (5) días hábiles contados a partir de la autorización del levante de estas. En dado
caso, se seguirá el mismo procedimiento establecido en este Reglamento para las mercaneias
averiadas que se detecten en zona primaria. Todos los gastos en que se incurran por concepto del
servicio que brinde la Administración aduanera para confirmar la averia correrán por cuenta del
declarante.

[Decreto 755-22, art. 163] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 163 — part 1 — page 80 — decreto-755-22.pdf
ARTICULO 163. Plazos, requisitos y procedimientos para ampararse en el procedimiento
de rectificación de la declaración aduanera por mercancías de más o de menos. El declarante
tendrá un plazo de cinco (5) días hábiles a partir del levante de las mercancías para comunicar a la
Administración aduanera correspondiente la constatación de mercancías de más o de menos,
debiendo aportar los elementos probatorios documentales que Justifiquen su solicitud.
PÁRRAFO I. Los documentos que deberá aportar el interesado son;
1) Reporte de inventario.
2) Comunicación del proveedor o vendedor donde haga constar el envío de mercancías de más o
de menos.
3) Imágenes, en foto o video, de las mercancías en exceso y del proceso de desembalaje de las
mercancías, entre otros elementos probatorios a ser solicitados por la Administración aduanera
para comprobar lo solicitado.
PARRAFO 11. La Administración aduanera designará una comisión y coordinará una visita a las
instalaciones del solicitante, para constatar y verificar lo solicitado, en cuyo caso el consignatario
estará obligado al pago de las tasas por servicio brindado como resultado del proceso de traslado
a sus instalaciones y verificación de las mercancías.
PÁRRAFO III. De comprobarse lo solicitado, la Administración aduanera levantará un acta de
mercancías faltantes o en exceso, lo que equivaldrá a un resultado de inspección. En caso de que
se trate de mercancías en exceso, se podrá admitir la rectificación de la declaración, para proceder
con el pago de los derechos e impuestos que correspondieren al momento de su importación, o
para su reembarque al proveedor. Si se trata de un faltante, la Administración aduanera autorizará
la rectificación de la declaración, procederá a preparar un informe detallado con las justificaciones
de corrección e instrumentará la solicitud de un crédito por concepto de derechos e impuestos para
una futura importación de este faltante, en cuyo caso esta importación deberá realizarse dentro del
plazo de seis (6) meses. Vencido dicho plazo, el crédito quedará sin efecto.
rm

[Decreto 755-22, art. 161] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 161 — Procedimiento para rectificación de la declaración de mercancías que hayan sido despachadas — part 1 — page 78 — decreto-755-22.pdf
ARTÍCULO 161. Procedimiento para rectificación de la declaración de mercancías que
hayan sido despachadas. El consignatario solicita una rectificación de la declaración vía el
sistema hábil, a la Administración aduanera competente por donde se haya realizado el levante de
las mercancías.
PARRAFO I. En el caso de que la rectificación de la declaración aduanera implique una
reliquidación por las diferencias de los derechos e impuestos a las mercancías, se procederá a
ím
notificar en un plazo de diez (10) días hábiles el monto con-espondiente dejado de pagar a la
Administración aduanera.
PÁRRAFO II. En el caso de que la rectificación de la declaración aduanera implique una
reliquidación que genere un reembolso o la aplicación de un crédito para futuras importaciones de
derechos e impuestos, se procederá a preparar un informe detallado con las justificaciones
correspondientes, el cual será ejecutado por el órgano competente de la DGA en un plazo no mayor
de treinta (30) dias hábiles, el cual podrá ser prorrogado por causas justificadas.

[Decreto 755-22, art. 165] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 165 — Procedimiento, requisitos y plazo para solicitar la sustitución — part 1 — page 81 — decreto-755-22.pdf
ARTÍCULO 165. Procedimiento, requisitos y plazo para solicitar la sustitución. Cuando las
mercancías no estén eonformes con el contrato de compraventa, el consignatario tendrá cuarenta
y cinco (45) días calendario, a partir del levante de estas, para informar a la Administración
aduanera correspondiente esta circunstancia y solicitar acogerse al procedimiento de sustitución.
Esta solicitud de sustitución deberá contener los siguientes datos, documentos e informaeiones:
1) Especificación de los vicios ocultos que presentan las mereancias o las razones por las que
estas no están conforme con el contrato de compraventa internacional, con inclusión de los
argumentos, imágenes, documentos, peritajes, especificaciones técnicas correspondientes que
soporten la no conformidad, intercambios de correos con el proveedor y carta del proveedor
que garantice la sustitución o que admita la no confonnidad de las mercancías.
2) Descripción detallada de las mereancias importadas y de las mercancías que las sustituirán,
con las informaciones y características que permitan su identificación e individualización, tales
como marcas, numeraciones, series, modelos o datos similares.
rm
```

</details>

---

## q08 · multi

**Question**

> Si Display proporciona información incorrecta a su agente aduanal y este presenta la declaración basándose en dicha información, ¿quién es legalmente responsable de las sanciones correspondientes: el importador, el agente aduanal o ambos?

**Reference answer**

> El agente responde por derechos, impuestos y multas derivados de sus acciones u omisiones, y el mandante responde cuando se acredita una eximente del agente. Si los tributos y sanciones provienen de datos o documentos inexactos o falsos aportados por el importador y el agente no pudo conocer esa inexactitud en las condiciones del artículo 50, el agente queda eximido.

**Agent's answer**

> El agente de Aduanas queda eximido de responsabilidad (tributos y sanciones) si estos provienen de la inexactitud o falsedad de datos y documentos proporcionados por el importador, siempre que no hubiera podido conocer dicha inexactitud al examinar las mercancías o por requerir análisis de laboratorio [Ley 168-21, art. 50]. En tales circunstancias, los mandantes (el importador) son responsables del pago de los derechos, impuestos y del valor total de las multas resultantes [Ley 168-21, art. 48].

**Passages retrieved** (1 search, 5 passages)

<details>
<summary>Search 1: Si Display proporciona información incorrecta a su agente aduanal y este presenta la declaración basándose en dicha información, ¿quién es legalmente responsable de las sanciones correspondientes: el importador, el agente aduanal o ambos?</summary>

```text
[Ley 168-21, art. 50] Ley 168-21 de Aduanas — Artículo 50 — Eximentes de responsabilidad para los agentes de Aduanas — part 1 — page 57 — ley-168-21.pdf
Artículo 50.- Eximentes de responsabilidad para los agentes de
Aduanas. El agente de Aduanas quedará eximido de responsabilidad en
LybS
los siguientes casos:
1) Del pago de todos los tributos y sanciones, si estos provienen de
V)
la inexactitud o falsedad de datos y documentos que el importador
hubiera proporcionado al agente de Aduanas, siempre que este último no
hubiera podido conocer dicha inexactitud o falsedad por no poder
examinar las mercancías, o debido al hecho de que al examinar las
mercancías, no se pueda apreciar a la vista, la inexactitud o falsedad
de las mismas y por requerir para su identificación de análisis
químico o de análisis de laboratorio, tratándose de mercancías que
mediante normas generales establezca la Dirección General de Aduanas;
2) Del pago de todos los tributos y sanciones que deriven de la
aplicación de un arancel preferencial cuando, de conformidad con algún
tratado internacional de los que la República Dominicana sea Parte, se
requiera de un certificado de origen para gozar de un trato
arancelario preferencial, siempre que se conserve copia del
certificado de origen que ampare las mercancías, conforme lo
establezcan los tratados comerciales correspondientes;
3) Del pago de todos los tributos y sanciones si estos provienen de la
inexactitud o falsedad en relación al valor en Aduanas, cuando e
mismo devenga del contrato de compraventa internacional y de las
condiciones de venta estipuladas por las partes.

[Ley 168-21, art. 205] Ley 168-21 de Aduanas — Artículo 205 — Suministro de información — part 1 — page 129 — ley-168-21.pdf
Artículo 205.- Suministro de información. El declarante será
¿5
responsable de suministrar la información y los datos reales y
necesarios para determinar la obligación tributaria aduanera,
especialmente respecto a la descripción de la mercancía, su
clasificación arancelaria, cantidad, tributos aplicables, cumplimiento
K\
de las regulaciones arancelarias y no arancelarias que rigen para las
mercancías, de conformidad con lo previsto en normas legales.

[Ley 168-21, art. 48] Ley 168-21 de Aduanas — Artículo 48 — Responsabilidad — part 1 — page 56 — ley-168-21.pdf
Artículo 48.- Responsabilidad. Los Agentes de Aduanas son
responsables, salvo la exclusión de responsabilidad prevista en el
artículo 50, del pago de los derechos e impuestos cuya aplicación y
fiscalización corresponda a Aduanas, y del total del valor de las
multas que resulten de faltas cometidas por su acción u omisión en los
despachos y gestiones de representación a su cargo.
Párrafo I: Los mandantes son responsables del pago de todos los
derechos e impuestos cuya aplicación y fiscalización corresponda a
Aduanas, cualquiera que sea su naturaleza y finalidad, así como del
total del valor de las multas que resulten de las faltas cometidas en
los despachos y gestiones de representación a cargo de los agentes de
Aduanas, cuando se demuestre que se reúnan cualquiera de las
condiciones eximentes de los agentes de Aduanas estipuladas por el
artículo 50 de esta ley.
Párrafo II: Los agentes de Aduanas y los apoderados especiales de
Aduanas son penal y civilmente responsables de toda acción u omisión
dolosa o culposa derivada de sus hechos personales, que lesionen o
puedan lesionar los intereses del fisco y que se encuentre previamente
tipificada, no pudiendo aplicarse responsabilidad solidaria en caso de
que la acción u omisión sea como consecuencia de la acción u omisión
dolosa o culposa de sus mandantes.

[Ley 168-21, art. 378] Ley 168-21 de Aduanas — Artículo 378 — Responsabilidad por sanciones a los empleados dependientes o representantes — part 1 — page 211 — ley-168-21.pdf
Artículo 378 .-Responsabilidad por sanciones a los empleados dependientes
o representantes. Las personas físicas o jurídicas, sociedades,
asociaciones y otras entidades colectivas serán solidariamente
responsables de las sanciones pecuniarias que se apliquen a sus
empleados, cualquier dependiente o sujeto autorizado que actúe como
tal o en su representación, en el ejercicio de sus funciones.
•-.
Párrafo: Esta responsabilidad solo tendrá lugar cuando los hechos
cometidos por el empleado o dependiente sean en beneficio de su
empleador o mandante.
. pío

[Ley 168-21, art. 377] Ley 168-21 de Aduanas — Artículo 377 — Responsabilidad de los que actúan en nombre o representación — part 1 — page 211 — ley-168-21.pdf
Artículo 377.- Responsabilidad de los que actúan en nombre o
representación. Los presidentes, vicepresidentes administradores,
gerentes, directores o representante de una persona jurídica,
sociedad, empresa, asociación o ente colectivo que incurrieren en un
ilícito tipificado o sancionados en la presente ley, serán
responsables por éstos, sin perjuicio de las penas que establece el
Código Penal y otras como el decomiso de las mercancías, bienes,
productos, objetos, sustancias o artículos y clausura de locales o
establecimientos de la persona jurídica, sociedades, asociaciones o
entidades colectivas que representan o con respecto a las cuales
actúan, que serán responsables solidariamente de las sanciones
pecuniarias correspondientes. '
```

</details>

---

## q13 · multi

**Question**

> ¿Necesito tener los documentos originales en físico o son suficientes las copias digitales que nos envían los proveedores?

**Reference answer**

> La factura comercial y el documento de transporte deben presentarse en original, que puede ser físico o electrónico. En la declaración anticipada se admiten documentos electrónicos o digitales aunque no estén en su forma original, siempre que cumplan los requisitos legales y normativos.

**Agent's answer**

> Para respaldar la declaración aduanera, la ley prevé el uso de documentos electrónicos o digitales, pero con matices según el tipo de trámite:
>
> * **Declaración anticipada:** Los documentos presentados pueden ser electrónicos, digitales o por cualquier medio de data, y no se les negarán efectos jurídicos, validez o fuerza obligatoria por el solo hecho de no ser presentados en su forma original [Ley 168-21, art. 208]. Esto no invalida la facultad de la Dirección General de Aduanas (DGA) para requerir inspecciones físicas o solicitar cualquier documento antes del despacho [Ley 168-21, art. 208].
> * **Declaración general:** La factura comercial debe presentarse en original (ya sea física, electrónica o por cualquier medio de data) [Ley 168-21, art. 204]. El documento de transporte puede ser original en formato físico o electrónico (conocimiento de embarque, carta de porte, guía aérea u otro equivalente) [Ley 168-21, art. 204].
> * **Fiscalización y conservación:** Durante visitas de la Comisión de Fiscalización, se pueden admitir copias de respaldo (*back up*) de documentos digitales e intercambios de correos electrónicos, sin perjuicio de que se verifiquen los documentos reales de las transacciones [Decreto 755-22, art. 52]. Además, los operadores aduaneros están obligados a conservar los documentos relativos a sus operaciones por un plazo de diez (10) años [Ley 168-21, art. 74].

**Passages retrieved** (2 searches, 10 passages)

<details>
<summary>Search 1: ¿Necesito tener los documentos originales en físico o son suficientes las copias digitales que nos envían los proveedores?</summary>

```text
[Decreto 755-22, art. 52] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 52 — Entrega de documentación a la Comisión de Fiscalización — part 1 — page 25 — decreto-755-22.pdf
ARTÍCULO 52. Entrega de documentación a la Comisión de Fiscalización. El responsable de
la Comisión de Fiscalización, durante la visita, puede solicitar a la persona fisica, empresa o
sociedad comercial fiscalizada, información o documentos relacionados a los hechos investigados,
dejando constancia de ello en el acta de visita. Los documentos requeridos deben ser entregados
bajo inventario, el cual estará debidamente firmado por su representante cuando se trate de
documentos en soporte fisico y si fuere posible también deberá ser sellado.
PÁRRAFO. Cuando se trate de documentos digitales, la Comisión de Fiscalización verifica el
sistema informático tomando o haciendo una copia de respaldo o back up de los archivos que
aporten información sobre las operaciones de comercio exterior, asi como de los documentos
reales que avalen las transacciones comerciales de las mismas, como son facturas comerciales,
transferencias bancarias, documentos de embarque, dígase, conocimientos de embarque, guías
aéreas o carta de porte terrestre, contratos de compraventa internacional de mercancías,
intercambios de correos electrónicos con el proveedor, agente de aduanas, transportista, contable
u otra persona vinculada que soporten la transacción, lista de empaques o packing list, notas de
crédito u otras modalidades de fmanciamiento en relación con la operación de compraventa,
órdenes de compras, cotizaciones de los proveedores, inventarios, entradas y salidas de diario,
ffi
ííáí^
relación de euentas por pagar a proveedores extranjeros, entradas de almaeén, correspondencias
comerciales y demás documentos relaeionados con su actividad comercial. Se dejará constaneia
de los doeumentos digitales en el aeta de visita.

[Ley 168-21, art. 74] Ley 168-21 de Aduanas — Artículo 74 — Plazos de conservación — part 1 — page 72 — ley-168-21.pdf
Artículo 74.- Plazos de conservación. Los operadores aduaneros deberán
Ly/6
conservar los documentos relativos a sus operaciones por el plazo de
diez (10) años, desde el momento en que se inicie la operación que ¡J\/
genera obligación ante la administración, sin perjuicio de lo
establecido en el Código Tributario.
Párrafo: La Dirección General de Aduanas conservará dichos documentos
por igual periodo.

[Decreto 755-22, art. 48] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 48 — Procedimiento de fiscalización electrónica — part 1 — page 23 — decreto-755-22.pdf
ARTÍCULO 48. Procedimiento de fiscalización electrónica. La fiscalización electrónica es el
procedimiento de comprobación del correcto cumplimiento de las obligaciones tributarias,
examinando la información contable y tributaria de los contribuyentes a través de revisiones
electrónicas, bajo dos modalidades:
1) Accediendo o conectándose directamente a los sistemas tecnológicos que sirvan de soporte a
dicha información, incluyendo aquellos que permiten la generación de libros o registros
impresos en hojas sueltas, sin importar que el procesamiento de datos se desarrolle en equipos
propios o arrendados, o que el servicio sea prestado por un tercero.
ííáí^
2) Estableciendo la obligatoriedad de la contabilidad electrónica y su envío en forma mensual a
la DGA.
PÁRRAFO. La fiscalización electrónica se inicia con la notificación de la comunicación
correspondiente vía el sistema informático a la persona sujeta a la fiscalización, debidamente
motivada por la Subdirección de Fiscalización, donde se establece el inicio, objeto preliminar y
período de la fiscalización electrónica, la identificación precisa del oficial de fiscalización
designado a tales efectos y la indicación de que la persona objeto de la fiscalización deberá
colaborar aportando los documentos y datos que considere relevantes.

[Ley 168-21, art. 204] Ley 168-21 de Aduanas — Artículo 204 — Documentos que deben acompañar la declaración — part 1 — page 128 — ley-168-21.pdf
Artículo 204.- Documentos que deben acompañar la declaración. La
declaración deberá acompañarse con los documentos que le sirven de
base, según el régimen aduanero de que se trate, que son los
siguientes:
M5
1) Factura comercial física, electrónica o por cualquier medio de
data, presentada en original;
2) Documento de transporte original físico o electrónico pudiendo ser
el conocimiento de embarque marítimo en cualquiera de su
características, carta de porte, guía aérea u otro document
equivalente presentados por cualquier medio de data o electrónico;
3) Certificado de origen de las mercancías, cuando proceda;
4) Licencias, permisos o certificados referidos al cumplimiento de las
restricciones y regulaciones no arancelarias a que estén sujetas las
mercancías, resoluciones y demás autorizaciones exigibles en razón de
su naturaleza y del régimen aduanero a que se destinen; y,
5) Otros documentos que requiera la Dirección General de Aduanas.

[Decreto 609-24, art. 26] Decreto 609-24, Reglamento de aplicación del Título III de la Ley 168-21 de Aduanas — Artículo 26 — Vigencia y renovación de garantia — part 1 — page 18 — decreto-609-24.pdf
ARTÍCULO 26. Vigencia y renovación de garantia. Cada año debe realizarse la renovación de
la garantía del operador aduanero, conforme al tipo de licencia aplicable. El interesado deberá
constituir una garantía según su nivel de riesgo, que garantice el cumplimiento de las obligaciones
a su cargo ante la DGA, en caso de que aplique. Para la renovación de la garantía deberán
depositarse los siguientes documentos:
1) Garantía, conforme al nivel de riesgo, constituida por el monto correspondiente, que
no será en ningún momento menor al monto establecido en la Ley de Aduanas de la
República Dominicana o sus reglamentos.
2) Certificación expedida por la Dirección General de Impuestos Internos (DGll), mediante
la cual se haga constar que está al día en el pago de las obligaciones tributarias.
3) En el caso de personas jurídicas, certificación de la Tesorería de Seguridad Social (TSS)
indicando que está al día con sus obligaciones y el listado actualizado de sus empleados.
PÁRRAFO. La DGA procederá a suspender provisionalmente la licencia, en el caso de que,
transcurrido el plazo de treinta (30) días hábiles de vencida la garantía, el titular no presente la
renovación de la misma.
```

</details>

<details>
<summary>Search 2: factura comercial original fisica electronica declaracion aduanera ley 168-21</summary>

```text
[Ley 168-21, art. 204] Ley 168-21 de Aduanas — Artículo 204 — Documentos que deben acompañar la declaración — part 1 — page 128 — ley-168-21.pdf
Artículo 204.- Documentos que deben acompañar la declaración. La
declaración deberá acompañarse con los documentos que le sirven de
base, según el régimen aduanero de que se trate, que son los
siguientes:
M5
1) Factura comercial física, electrónica o por cualquier medio de
data, presentada en original;
2) Documento de transporte original físico o electrónico pudiendo ser
el conocimiento de embarque marítimo en cualquiera de su
características, carta de porte, guía aérea u otro document
equivalente presentados por cualquier medio de data o electrónico;
3) Certificado de origen de las mercancías, cuando proceda;
4) Licencias, permisos o certificados referidos al cumplimiento de las
restricciones y regulaciones no arancelarias a que estén sujetas las
mercancías, resoluciones y demás autorizaciones exigibles en razón de
su naturaleza y del régimen aduanero a que se destinen; y,
5) Otros documentos que requiera la Dirección General de Aduanas.

[Decreto 755-22, art. 213] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 213 — part 1 — page 96 — decreto-755-22.pdf
ARTÍCULO 213. Antes del proceso de la verificación física o documental, la empresa de
transporte expreso internacional presentará y adjuntará la factura comercial.

[Ley 168-21, art. 197] Ley 168-21 de Aduanas — Artículo 197 — Declaración aduanera — part 1 — page 124 — ley-168-21.pdf
Articulo 197.- Declaración aduanera. La declaración aduanera
constituye la manifestación de la voluntad mediante la cual el
r f
consignante, consignatario, importador, exportador, o su representante,
somete la mercancía a un régimen aduanero para su despacho, y en la
que se suministran los detalles que la Aduana requiere para la
aplicación del régimen seleccionado.
Párrafo I: Con la declaración se formaliza la destinación aduanera
que consiste en expresar libre y voluntariamente el régimen aduane
al cual van a ser sometidas las mercancías y se aceptan las
obligaciones que éste impone, previo cumplimiento de las formalidades
exigibles para cada régimen.
Párrafo II: La declaración aduanera deberá efectuarse por transmisión
electrónica de datos y cuando esto sea materialmente imposible, la
Dirección General de Aduanas podrá establecer excepcionalmente otras
formas de declaración.

[Ley 168-21, art. 208] Ley 168-21 de Aduanas — Artículo 208 — Declaración anticipada — part 1 — page 129 — ley-168-21.pdf
Artículo 208.- Declaración anticipada. Es la declaración que se
presenta cuando las mercancías no han llegado a zona primaria aduanera
oao-
y el declarante posee los documentos o informaciones correspondientes,
la cual tiene por finalidad exclusiva el avance de los trámites, la
que sólo tendrá efectos jurídicos cuando se presenten todos los
elementos de la obligación tributaria aduanera.
Párrafo: Les documentos a presentar en la declaración anticipada
pueden ser electrónicos, digitales o por cualquier tipo de data a los
cuales no se les negarán efectos jurídicos, validez o fuerza
obligatoria, por la sola razón de que están en dicha forma o en razón
de no haber sido presentados en su forma original, siempre y cuando
cumplan con todos los requisitos de la ley y normas aplicables. No
obstante, en modo alguno esto invalida que la Dirección General de
Aduanas ejerza su control aduanero, requiera inspección física o
cualquier documento antes del despacho.

[Ley 168-21, art. 207] Ley 168-21 de Aduanas — Artículo 207 — Forma de declaración — part 1 — page 129 — ley-168-21.pdf
Artículo 207.- Forma de declaración. En todas las destinaciones
aduaneras, la declaración de las mercancías puede efectuarse de manera -v¿S
anticipada (antes de la llegada de las mismas), concurrentemente a su
llegada o con posterioridad a la misma en la forma prevista en esta
ley.
```

</details>

---

## q15 · single

**Question**

> Cuando un proveedor nos incluye piezas de repuesto o muestras sin costo adicional, ¿tenemos que declararlas y asignarles un valor aduanero?

**Reference answer**

> Toda mercancía que arribe o salga del territorio aduanero debe declararse aunque no esté sujeta al pago de tributos, salvo tránsito o transbordo internacional. Los documentos no cubren: cómo determinar el valor aduanero de las muestras y repuestos suministrados gratuitamente.

**Agent's answer**

> No puedo responder a esta pregunta con los documentos disponibles. Consulte a su agente de aduanas.

**Passages retrieved** (2 searches, 10 passages)

<details>
<summary>Search 1: Cuando un proveedor nos incluye piezas de repuesto o muestras sin costo adicional, ¿tenemos que declararlas y asignarles un valor aduanero?</summary>

```text
[Decreto 755-22, art. 148] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 148 — Contenido de una declaración aduanera — part 3 — page 65 — decreto-755-22.pdf
1) Bienes y servicios suministrados al importador, gratuitamente o a precio reducido y
utilizados en la producción y venta para la exportación de las mercancías importadas.
m) Cánones y derechos de licencia.
n) Cualquier parte del producto de la reventa, cesión o utilización posterior que se revierta
al vendedor de manera directa o indirecta.
o) Gastos de entrega hasta el lugar de importación.
p) Gastos de transporte por manejo y entrega en el exterior hasta el lugar de empaque,
q) Gastos de transporte desde el lugar de embarque hasta lugar de importaeión.
r) Gastos de carga, descarga y manipulación,
s) Seguro.
t) Gastos de entregas postenores a la importación.
u) Gastos de construcción, araiado, montaje, mantenimiento, asistencia técnica,
realizados después de la importación.
v) Derechos de aduanas y otros impuestos.
w) Intereses.
x) Otros gastos.
i) Datos de contenedores o camiones. Indicar los números de contenedores y sus respectivos
números de los sellos de seguridad.
j) OBSERVACIONES. Esta sección puede ser utilizada indistintamente por la Aduana, el
importador o exportador o su representante, para la aclaración necesaria.
k) Datos complementarios. Mediante norma general podrán establecerse otros datos orientados
a garantizar el control de la Aduana, atendiendo a la característica y valor de la mercancía y al
nivel de riesgo del operador.
PARRAFO III. Solo para los regímenes de zona franca industrial de exportación y de admisión
temporal para perfeccionamiento activo, se requiere datos relativos a la exportación, tales como:
1) Valor de la materia prima importada utilizada, expresado en dólares estadounidenses.
2) Valor de la materia prima locales, expresado en dólares estadounidenses.
3) Otras informaciones requeridas mediante norma general.
PÁRRAFO IV. Para el caso de los vehículos, se requerirán los siguientes datos:
1) Año de fabricación.
2) Capacidad de carga, expresada en toneladas métricas.
3) Color.
4) Fuerza motriz.
5) Marca;
6) Modelo.
rm
7) Motor o número de serie.
8) Número de chasis.
9) Cantidad de pasajeros.
10) Cantidad de puertas.
11) Tipo de vehículo.
12) Datos del odómetro.
13) Tipo de propulsión.
14) Tipo de tracción.

[Ley 168-21, art. 325] Ley 168-21 de Aduanas — Artículo 325 — Aprovisionamiento de a bordo y suministros — part 1 — page 181 — ley-168-21.pdf
Artículo 325.- Aprovisionamiento de a bordo y suministros. Se ¿\
considerarán aprovisionamiento de a bordo y suministros:
1) Las mercancías destinadas a ser consumidas por los pasajeros y los
miembros de la tripulación a bordo de las embarcaciones o aviones, que
sean vendidas o no;
2) Las mercancías necesarias para el funcionamiento y mantenimiento de
las embarcaciones o aviones, inclusive los combustibles, carburantes,
Li*>
lubricantes y repuestos; y
3) Las grúas, chasis, montacargas, cabezotes, generadores eléctricos
de contenedores refrigerados, equipos de ayuda a la navegación y los
que sean utilizados como soporte de las operaciones marítimas y
portuarias.

[Ley 168-21, art. 316] Ley 168-21 de Aduanas — Artículo 316 — Valor aduanero — part 1 — page 178 — ley-168-21.pdf
Artículo 316.- Valor aduanero. En la guía aérea de envíos de entrega
rápida de la empresa de servicios de entrega rápida, el embarcador o
consignante deberá declarar el contenido y valor en Aduanas del envío,
los cuales pueden ser aceptados por la Aduana para efecto de comprobar
la correcta categoría donde fuera relevante y para el cálculo o
exención de derechos e impuestos.
Párrafo: En caso de no admitirse o no existir la factura, se aplicarán
las disposiciones del reglamento sobre valoración de las mercancías.

[Decreto 609-24, art. 8] Decreto 609-24, Reglamento de aplicación del Título III de la Ley 168-21 de Aduanas — Artículo 8 — Importadores y exportadores ocasionales — part 2 — page 8 — decreto-609-24.pdf
PÁRRAFO IV. A los efectos del presente Reglamento, se considerarán ocasionales aquellos
pasajeros que no viajen más de dos (2) veces en un período de un (1) año, y que su equipaje
contenga mercancías cuyo monto no exceda los quinientos dólares de los Estados Unidos de
América con 00/100 (ÚS$500.00), salvo en los períodos de gracia navideña aplicada a los
residentes en el extranjero.

[Ley 168-21, art. 260] Ley 168-21 de Aduanas — Artículo 260 — Incorporación de valor a las mercancías — part 1 — page 156 — ley-168-21.pdf
Artículo 260.- Incorporación de valor a las mercancías. Los bienes y
servicios incorporados en el extranjero a las mercancías nacionales o
nacionalizadas, que hubiesen salido temporalmente para ser reparadas o
procesadas, estarán sujetas al pago de los impuestos correspondientes.
Párrafo: La base imponible de las mercancías reimportadas que hayan
sido sometidas a transformación, elaboración o reparación, será
determinada de acuerdo con el reglamento de valoración aduanera
vigente.
```

</details>

<details>
<summary>Search 2: mercancías sin valor comercial muestras gratuitas piezas de repuesto aduana</summary>

```text
[Ley 168-21, art. 324] Ley 168-21 de Aduanas — Artículo 324 — Exención de otras mercancías — part 1 — page 181 — ley-168-21.pdf
Artículo 324.- Exención de otras mercancías. Desde el primero de
diciembre de cada año, y hasta el día siete del mes de enero, se
permitirá la importación libre del pago de tributos, de regalos por
valor aduanero de hasta un monto razonable a ser determinado por la
Dirección General de Aduanas, cada año, para todos aquellos ciudadanos
dominicanos que tengan un mínimo de seis (6) meses consecutivos sin
V)
haber ingresado al país.
i»
Párrafo: Se exceptúan de la exención prevista en este artículo, los
vehículos de motor, las armas de fuego y aquellas mercancías
consideradas materia prima industrial o insumos del sector industrial
o agrícola, incluyendo combustibles y sus derivados.
a€> c

[Decreto 609-24, art. 8] Decreto 609-24, Reglamento de aplicación del Título III de la Ley 168-21 de Aduanas — Artículo 8 — Importadores y exportadores ocasionales — part 2 — page 8 — decreto-609-24.pdf
PÁRRAFO IV. A los efectos del presente Reglamento, se considerarán ocasionales aquellos
pasajeros que no viajen más de dos (2) veces en un período de un (1) año, y que su equipaje
contenga mercancías cuyo monto no exceda los quinientos dólares de los Estados Unidos de
América con 00/100 (ÚS$500.00), salvo en los períodos de gracia navideña aplicada a los
residentes en el extranjero.

[Ley 168-21, art. 277] Ley 168-21 de Aduanas — Artículo 277 — Condiciones — part 1 — page 165 — ley-168-21.pdf
Artículo 277.- Condiciones. Las condiciones para la aplicación de este
régimen son:
1) Que se trate de mercancías idénticas, por su especie, calidad y
características técnicas, a las adquiridas en el mercado interno y
hayan sido utilizadas en la producción o elaboración del bien
exportado;
2) Que se trate del fabricante o productor de los bienes exportados
previamente; y,
3) Que el fabricante o productor haya exportado, durante el año
anterior, mercancías por valor FOB, superior o igual a cinco mil
dólares (US$5,000.00) de los Estados Unidos de Norteamérica o su
equivalente en moneda nacional.
5f

[Ley 168-21, art. 265] Ley 168-21 de Aduanas — Artículo 265 — Tipos de mercancías — part 1 — page 158 — ley-168-21.pdf
Artículo 265.- Tipos de mercancías. Podrán acogerse a este régimen,
las siguientes mercancías extranjeras:
1) Las destinadas a ser exhibidas en ferias, exposiciones, congresos,
seminarios o talleres;
1/
2) Las que se utilizan para la demostración de productos y sus
características, pruebas de calidad, exhibición, publicidad,
propaganda y otros, siempre que no sean comercializadas;
3) El vestuario, máquinas, aparatos, útiles, instrumentos musicales,
vehículos y animales a ser utilizados en espectáculos teatrales o
circenses o en eventos de entretenimiento público similares;
4) Las producciones cinematográficas a ser utilizadas en ferias,
t~y$
exposiciones y seminarios; equipo y material cinematográfico;
5) Películas cinematográficas, cintas magnéticas, películas
magnetizadas y otros soportes de sonido e imagen, con el fin de ser
sonorizados, doblados, exhibidos o reproducidos, siempre y cuando
estén autorizados por el titular de los derechos de autor;
6) Los elementos de transporte o envases reutilizables que sirvan para
la manipulación y protección de mercancías;
7) Vehículos de ciudadanos extranjeros que visitan el país en calidad
de turistas, estudiantes y deportistas, debiendo estos ser acreditados
ante la Aduana de ingrese-
Sí Vehículos, equipos y útiles destinados a actividades deportivas;
9) Los medios de transporte con fines comerciales, se encuentren
cargados o no, que no sean utilizados para transporte interno dentro
del territorio aduanero;
10) Equipos que permanecen dentro de la zona primaria aduanera,
necesarios para la operación de carga y descarga de los medios de
transporte internacional de pasajeros, carga y correo;
11) Equipos necesarios para la navegación aérea y marítima;
12) Unidades de transporte (contenedores en todas sus modalidades) se
utilicen o no en zona primaria aduanera; /$*i s
13) Los vehículos que circulen a través de la frontera terrestre, con
pasajeros o mercancías, por el tiempo que establezca la autoridad
aduanera;
14) Equipo y material de prensa, radiodifusión y televisión; y equipo
y material necesario para el ejercicio del arte, oficio, profesión y
ocupación de una persona;
15) Las naves marítimas o aeronaves civiles extranjeras que ingresen a
-m
territorio aduanero, siempre que este no forme parte normal de su
trayecto;
16) Equipos para atender situaciones de emergencias originadas por
catástrofes o fenómenos naturales;
17) Las mercancías que sirven de apoyo tecnológico o complemento de [^
investigación científica, autorizada por la autoridad competente,
incluyendo los instrumentos o herramientas personales de los
científicos;

[Decreto 755-22, art. 166] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 166 — Condiciones para la autorización de sustitución — part 1 — page 82 — decreto-755-22.pdf
ARTÍCULO 166. Condiciones para la autorización de sustitución. La Administración
aduanera efectuará las diligencias y verificaciones tanto documentales como físicas para acreditar
que las mercancías no se encuentran conforme con el contrato de compraventa, además, la
autorizaeión estará sujeta a las condiciones siguientes:
1) Que las mercancías no sean conformes con el contrato de compraventa.
2) Que las mercancías no hayan sido elaboradas, transformadas, reparadas o usadas en el país,
salvo que dicha utilización haya sido indispensable para constatar sus defectos o no
conformidad.
3) Que las mercancías a sustituir sean plenamente identificahles e individualizables mediante
números, series, modelos o datos similares.
4) Que las mercancías a sustituir se encuentren en la misma cantidad y estado que presentaban
cuando fueron importadas.
5) Que el declarante realice el pago de las tasas y cargos correspondientes como consecuencia de
los costos en que haya incurrido la Administración aduanera por los servicios prestados en la
verificación de las mercancías.
6) Que el suplidor reconozca la no conformidad de las mercancías, según los términos del contrato
de compraventa.
```

</details>

---

## q16 · single

**Question**

> Si compramos mercancía bajo condiciones FOB, ¿qué gastos de transporte, seguro y otros conceptos debo comunicarle al agente aduanal para que calcule correctamente los impuestos de importación?

**Reference answer**

> La declaración del valor en aduanas incluye el Incoterm pactado, gastos de entrega hasta el lugar de importación, transporte y manejo en el exterior hasta el lugar de empaque, transporte desde el embarque hasta la importación, carga, descarga, manipulación y seguro. Los documentos no cubren: una regla expresa de adición de cada concepto al precio FOB.

**Agent's answer**

> Para que el agente aduanal calcule correctamente los impuestos y la base imponible en una importación bajo condición FOB, debe comunicarle los siguientes conceptos vinculados al valor en aduana que deben declararse en la Declaración Única Aduanera (DUA) [Decreto 755-22, art. 148]:
>
> * Gastos de transporte por manejo y entrega en el exterior hasta el lugar de empaque [Decreto 755-22, art. 148].
> * Gastos de transporte desde el lugar de embarque hasta el lugar de importación [Decreto 755-22, art. 148].
> * Gastos de carga, descarga y manipulación [Decreto 755-22, art. 148].
> * Seguro [Decreto 755-22, art. 148].
> * Gastos de entrega hasta el lugar de importación [Decreto 755-22, art. 148].
> * Costos de envase y embalajes [Decreto 755-22, art. 148].
> * Comisiones y corretaje, a excepción de las comisiones de compra [Decreto 755-22, art. 148].

**Passages retrieved** (2 searches, 10 passages)

<details>
<summary>Search 1: Si compramos mercancía bajo condiciones FOB, ¿qué gastos de transporte, seguro y otros conceptos debo comunicarle al agente aduanal para que calcule correctamente los impuestos de importación?</summary>

```text
[Decreto 755-22, art. 148] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 148 — Contenido de una declaración aduanera — part 3 — page 65 — decreto-755-22.pdf
1) Bienes y servicios suministrados al importador, gratuitamente o a precio reducido y
utilizados en la producción y venta para la exportación de las mercancías importadas.
m) Cánones y derechos de licencia.
n) Cualquier parte del producto de la reventa, cesión o utilización posterior que se revierta
al vendedor de manera directa o indirecta.
o) Gastos de entrega hasta el lugar de importación.
p) Gastos de transporte por manejo y entrega en el exterior hasta el lugar de empaque,
q) Gastos de transporte desde el lugar de embarque hasta lugar de importaeión.
r) Gastos de carga, descarga y manipulación,
s) Seguro.
t) Gastos de entregas postenores a la importación.
u) Gastos de construcción, araiado, montaje, mantenimiento, asistencia técnica,
realizados después de la importación.
v) Derechos de aduanas y otros impuestos.
w) Intereses.
x) Otros gastos.
i) Datos de contenedores o camiones. Indicar los números de contenedores y sus respectivos
números de los sellos de seguridad.
j) OBSERVACIONES. Esta sección puede ser utilizada indistintamente por la Aduana, el
importador o exportador o su representante, para la aclaración necesaria.
k) Datos complementarios. Mediante norma general podrán establecerse otros datos orientados
a garantizar el control de la Aduana, atendiendo a la característica y valor de la mercancía y al
nivel de riesgo del operador.
PARRAFO III. Solo para los regímenes de zona franca industrial de exportación y de admisión
temporal para perfeccionamiento activo, se requiere datos relativos a la exportación, tales como:
1) Valor de la materia prima importada utilizada, expresado en dólares estadounidenses.
2) Valor de la materia prima locales, expresado en dólares estadounidenses.
3) Otras informaciones requeridas mediante norma general.
PÁRRAFO IV. Para el caso de los vehículos, se requerirán los siguientes datos:
1) Año de fabricación.
2) Capacidad de carga, expresada en toneladas métricas.
3) Color.
4) Fuerza motriz.
5) Marca;
6) Modelo.
rm
7) Motor o número de serie.
8) Número de chasis.
9) Cantidad de pasajeros.
10) Cantidad de puertas.
11) Tipo de vehículo.
12) Datos del odómetro.
13) Tipo de propulsión.
14) Tipo de tracción.

[Decreto 755-22, art. 148] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 148 — Contenido de una declaración aduanera — part 2 — page 65 — decreto-755-22.pdf
3) Teléfonos.
4) Correo Electrónico.
5) Número de identidad fiscal o personal o número de pasaporte, cuando proceda.
e) De la agencia de aduanas o del agente de aduanas autorizado:
1) Nombre del agente de aduanas y agencia aduanal autorizada.
2) Número de la resolución y la dirección de la agencia de aduanas.
3) Registro Nacional de Contribuyente (RNC).
rm
^ Regímenes aduaneros:
1) Régimen aduanero al cual se acoge la mercancía importada o exportada y su respectivo
código.
g) Preferencias arancelarias:
1) Acuerdo comercial de libre comercio a aplicar.
h) De las mercancías. Informaciones referentes a las mercancías importadas o exportadas, tales
como:
1) Descripción de la mercancía.
2) Código arancelario: Subpartida arancelaria a ocho (8) dígitos de las mercancias, de acuerdo
con el código numérico del arancel de Aduanas que se acoge al sistema armonizado de
designación y codificación de mercancía.
3) Detalle de las características que permitan su clara e inmediata identificación.
4) Condición de las mercancías. Por ejemplo: nuevas, usadas, defectuosas, reconstruidas, o
reacondicionadas.
5) País de origen y procedencia: Código del país de origen y procedencia de las mercancías
importadas.
6) Cantidad: Indicar la cantidad de la mercancía importada o exportada, según la unidad de
medida correspondiente.
7) Unidad de medida: Indiear la cantidad de unidades importadas o exportadas, según el
sistema métrico decimal. Si son mercancías exportadas, indicar el peso bruto. Si son
mercancías importadas, indicar el peso neto y el bruto.
8) Valor (US$): Indiear el valor en dólares estadounidenses que figure en la faetura comercial.
En caso de que los valores facturados estén expresados en moneda distinta a la indicada,
debe hacerse la conversión a la tasa oficial aplicable al momento de la transacción
utilizando la tasa publicada por la autoridad monetaria y financiera.
9) Informaciones vinculadas a la operación de compraventa internacional que forman parte
de la Declaraeión del Valor en Aduanas (DVA), tales eomo:
a) Término de eomercio internacional o "Incoterm" pactado.
ííáí^
b) Nivel comercial de importador, mayorista o minorista.
c) Condiciones de la venta.
d) Si existe vinculación o no entre el importador y el proveedor.
e) Si ha influido la vinculación en el valor declarado.
f) Nombre o razón social del intermediario, en caso de que aplique.
g) Precio neto según factura.
h) Pagos directos, descuentos retroactivos u otros.
i) Forma de pago.
j) Comisiones, corretaje, excepto las comisiones de compra,
k) Costo de envase y embalajes.

[Ley 168-21, art. 300] Ley 168-21 de Aduanas — Artículo 300 — Información requerida — part 1 — page 173 — ley-168-21.pdf
Artículo 300.- Información requerida. El transportista o el
representante del medio de transporte destinado al cabotaje,
presentará a la administración de Aduana correspondiente, antes del
embarque de las mercancías, un manifiesto con información referente a LyV)
la nave, clase y descripción de la mercancía que conduce, puerto de
destino y nombre del remitente y del destinatario, siendo obligación!
de ellos hacer cualquier corrección o adición que fuere necesaria
antes de la salida de la nave.

[Ley 168-21, art. 80] Ley 168-21 de Aduanas — Artículo 80 — Base imponible y su determinación — part 1 — page 74 — ley-168-21.pdf
Artículo 80.- Base imponible y su determinación. La base imponible en i
la determinación de los tributos aduaneros será la que disponga la C
legislación nacional.
r'C
Párrafo I: Para los impuestos ad valorem se determinará conforme a los
métodos establecidos en el Artículo VII sobre el Acuerdo del Valor de
la OMC, así como los elementos cuantitativos previstos en la
legislación nacional.
Lfb)
Párrafo II: Para el cálculo de la base imponible, los valores
expresados en moneda extranjera serán convertidos a moneda nacional,
al tipo de cambio oficial de venta determinado por el Banco Central
de la República Dominicana, de acuerdo a información del mercado
cambiario vigente a la fecha en que surja el hecho generador previsto
en la ley.

[Decreto 609-24, art. 34] Decreto 609-24, Reglamento de aplicación del Título III de la Ley 168-21 de Aduanas — Artículo 34 — Requisitos para la obtención de la licencia de agente de aduanas — part 3 — page 22 — decreto-609-24.pdf
2) Constantica de haber aprobado los exámenes de suficiencia establecidos en el artículo 35
del presente Reglamento y proporcionar copia de los títulos de las personas que llevarán a
cabo la gestión ante la aduana de la empresa sean, socios, accionistas, administradores,
miembros del consejo de administración o de gerencia, representantes, empleados o
personal vinculado a tal gestión, que certifiquen haber realizado e 1 Curso Básico de
Técnicas Aduaneras.
3) Constituir una garantía con vigencia de un (1) año, emitida por una entidad debidamente
constituida para tales fines y aprobada por el regulador correspondiente, la cual será
depositada en la DGA, para garantizar el cumplimiento de las obligaciones a cargo de los
agentes de aduanas ante la DGA, por un monto de diez millones de pesos dominicanos
con 0/100 (RD$ 10,000,000.00), ajustada anualmente por inflación. El hecho de que la
primera garantía sea de seguro no impide que la DGA le exija la constitución de otro tipo
de garantía o el aumento de esta, atendiendo al riesgo mostrado en sus actividades y el
impacto fiscal correspondiente al monto de sus operaciones.
```

</details>

<details>
<summary>Search 2: gastos de transporte seguro valor en aduana aduanas FOB declaracion</summary>

```text
[Decreto 755-22, art. 148] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 148 — Contenido de una declaración aduanera — part 3 — page 65 — decreto-755-22.pdf
1) Bienes y servicios suministrados al importador, gratuitamente o a precio reducido y
utilizados en la producción y venta para la exportación de las mercancías importadas.
m) Cánones y derechos de licencia.
n) Cualquier parte del producto de la reventa, cesión o utilización posterior que se revierta
al vendedor de manera directa o indirecta.
o) Gastos de entrega hasta el lugar de importación.
p) Gastos de transporte por manejo y entrega en el exterior hasta el lugar de empaque,
q) Gastos de transporte desde el lugar de embarque hasta lugar de importaeión.
r) Gastos de carga, descarga y manipulación,
s) Seguro.
t) Gastos de entregas postenores a la importación.
u) Gastos de construcción, araiado, montaje, mantenimiento, asistencia técnica,
realizados después de la importación.
v) Derechos de aduanas y otros impuestos.
w) Intereses.
x) Otros gastos.
i) Datos de contenedores o camiones. Indicar los números de contenedores y sus respectivos
números de los sellos de seguridad.
j) OBSERVACIONES. Esta sección puede ser utilizada indistintamente por la Aduana, el
importador o exportador o su representante, para la aclaración necesaria.
k) Datos complementarios. Mediante norma general podrán establecerse otros datos orientados
a garantizar el control de la Aduana, atendiendo a la característica y valor de la mercancía y al
nivel de riesgo del operador.
PARRAFO III. Solo para los regímenes de zona franca industrial de exportación y de admisión
temporal para perfeccionamiento activo, se requiere datos relativos a la exportación, tales como:
1) Valor de la materia prima importada utilizada, expresado en dólares estadounidenses.
2) Valor de la materia prima locales, expresado en dólares estadounidenses.
3) Otras informaciones requeridas mediante norma general.
PÁRRAFO IV. Para el caso de los vehículos, se requerirán los siguientes datos:
1) Año de fabricación.
2) Capacidad de carga, expresada en toneladas métricas.
3) Color.
4) Fuerza motriz.
5) Marca;
6) Modelo.
rm
7) Motor o número de serie.
8) Número de chasis.
9) Cantidad de pasajeros.
10) Cantidad de puertas.
11) Tipo de vehículo.
12) Datos del odómetro.
13) Tipo de propulsión.
14) Tipo de tracción.

[Ley 168-21, art. 316] Ley 168-21 de Aduanas — Artículo 316 — Valor aduanero — part 1 — page 178 — ley-168-21.pdf
Artículo 316.- Valor aduanero. En la guía aérea de envíos de entrega
rápida de la empresa de servicios de entrega rápida, el embarcador o
consignante deberá declarar el contenido y valor en Aduanas del envío,
los cuales pueden ser aceptados por la Aduana para efecto de comprobar
la correcta categoría donde fuera relevante y para el cálculo o
exención de derechos e impuestos.
Párrafo: En caso de no admitirse o no existir la factura, se aplicarán
las disposiciones del reglamento sobre valoración de las mercancías.

[Decreto 755-22, art. 148] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 148 — Contenido de una declaración aduanera — part 1 — page 65 — decreto-755-22.pdf
ARTÍCULO 148. Contenido de una declaración aduanera. La declaración aduanera se
realizará a través del formato denominado Declaración Única Aduanera (DUA), que es el
documento eleetrónieo o físico mediante el eual los importadores y exportadores, o sus
representantes autorizados, declaran las mercancías y la someten a un régimen aduanero para que
estas puedan ingresar o egresar del territorio nacional.
PÁRRAFO 1. El documento de declaraeión debe eontener información sobre el comprador, el
vendedor, la descripción de la mercancía y todo aquello relativo con la cantidad, la naturaleza y el
origen de las mercaneías, así como informaciones propias de regímenes especiales para la
determinaeión del eoeficiente técnico como zonas francas y admisión temporal, entre otros, con el
fin de determinar los tributos y tasas por servieio, establecidos para la importación y exportación
de las mereancías.
PÁRRAFO II. El contenido de la declaración aduanera puede variar en función de la evolueión
del comereio internacional y de la dinámica de la política comercial del país. Sin perjuicio de lo
anterior, el eontenido básico de toda declaración aduanera será el siguiente:
a) De la carga:
1) La declaraeión debe indicar si es para una importación o si es una exportación.
2) Fecha y hora de presentación.
3) Nombre o código del puerto, aeropuerto o paso fronterizo habilitado de salida o entrada de
la mercancía.
4) País de procedencia o salida, con su respectivo código.
5) Nombre del eonsignante o consignatario de la mercancía.
6) Número del conocimiento de embarque, guía aérea, carta de porte o de ruta.
b) Del medio de transporte:
Ííá^
1) Nombre del agente representante del transportista internacional.
2) Nombre del medio de transporte, nacionalidad y número de viaje.
3) Cuando se trate de un medio de transporte terrestre, la matricula o placa del camión y la
indicación de la póliza de seguro al día, cédula de identidad y electoral del conductor y
nombre de la empresa.
c) Del importador y exportador. En la declaración deben indicarse los datos que identifican y
permiten localizar al dueño de las mercancias:
1) Nombre o razón social.
2) Registro Nacional de Contribuyente (RNC), número de cédula de identidad y electoral o
número de pasaporte, cuando proceda.
3) Domicilio comercial.
4) Teléfonos y correo electrónico.
d) Del proveedor y comprador. Deben indicarse los datos que identifican y permiten localizar
al suplidor y comprador de las mercancias:
1) Nombre o razón social.
2) Domicilio comercial.

[Decreto 755-22, art. 189] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 189 — part 1 — page 91 — decreto-755-22.pdf
ARTÍCULO 189. El manifiesto de carga expresa deberá confeccionarse acorde a los requisitos y
formalidades establecidos por el presente Reglamento, en el cual tendrá que describirse
ft
íím
separadamente los envíos que contengan lo siguiente:
1) Correspondencias y documentos con la indicación del peso en kilogramos.
2) Mercancías cuyo valor CIF sea menor o igual a los doscientos dólares estadounidenses con
00/100 (US$200.00).
3) Mercancías cuyo valor individual CIF sea superior a los doscientos dólares estadounidenses
con 00/100 (US$200.00), pero inferior a los dos mil dólares estadounidenses (US$2,000.00).
4) Mercancías con valor CIF superior a los dos mil dólares estadounidenses con 00/100
(US$2,000.00), o mercancías que, aun siendo menor de este valor, estén expresamente
excluidas de la categoría A, B y C, conforme lo establece este Reglamento.

[Ley 168-21, art. 197] Ley 168-21 de Aduanas — Artículo 197 — Declaración aduanera — part 1 — page 124 — ley-168-21.pdf
Articulo 197.- Declaración aduanera. La declaración aduanera
constituye la manifestación de la voluntad mediante la cual el
r f
consignante, consignatario, importador, exportador, o su representante,
somete la mercancía a un régimen aduanero para su despacho, y en la
que se suministran los detalles que la Aduana requiere para la
aplicación del régimen seleccionado.
Párrafo I: Con la declaración se formaliza la destinación aduanera
que consiste en expresar libre y voluntariamente el régimen aduane
al cual van a ser sometidas las mercancías y se aceptan las
obligaciones que éste impone, previo cumplimiento de las formalidades
exigibles para cada régimen.
Párrafo II: La declaración aduanera deberá efectuarse por transmisión
electrónica de datos y cuando esto sea materialmente imposible, la
Dirección General de Aduanas podrá establecer excepcionalmente otras
formas de declaración.
```

</details>

---

## q19 · single

**Question**

> Si nuestro contenedor es seleccionado para una inspección física, ¿puede estar presente alguien de Display? ¿Quién debe asumir los gastos de apertura, descarga e inspección del contenedor?

**Reference answer**

> Cuando Aduanas requiera el reconocimiento de las mercancías, debe citar en un plazo razonable al importador o consignatario para que asista personalmente o por medio de apoderado. Los documentos no cubren: quién asume los gastos de apertura, descarga e inspección.

**Agent's answer**

> Para la verificación o reconocimiento físico de las mercancías, se requiere la presencia del importador, consignatario, exportador o de su apoderado o representante [Decreto 755-22, art. 75].
>
> No cubierto por los documentos: Quién debe asumir los gastos de apertura, descarga e inspección del contenedor, ni si específicamente puede estar presente alguien de Display (salvo que sea el representante o apoderado del importador/consignatario). Consulte a su agente de aduanas.

**Passages retrieved** (3 searches, 15 passages)

<details>
<summary>Search 1: Si nuestro contenedor es seleccionado para una inspección física, ¿puede estar presente alguien de Display? ¿Quién debe asumir los gastos de apertura, descarga e inspección del contenedor?</summary>

```text
[Ley 168-21, art. 231] Ley 168-21 de Aduanas — Artículo 231 — Verificación, inspección o aforo físico y documental — part 1 — page 141 — ley-168-21.pdf
Artículo 231.- Verificación, inspección o aforo físico y documental.
Es el examen físico y documental que permite al funcionario autorizado
verificar, física y documentalmente, el cumplimiento de los elementos
determinantes de la obligación tributaria aduanera, tales como
naturaleza, origen, procedencia, peso, clasificación arancelaria,
estado, cantidad, valor y demás características o condiciones que las
identifiquen e individualicen, así como el cumplimiento de las
condiciones establecidas en el régimen aduanero al cual fue declarado
las mercancías.
Párrafo I: El examen físico y documental podrá realizarse en forma
total o parcial, y deberá realizarse dentro de las ocho (8) horas
siguientes conforme al sistema de riesgo y los protocolos y
tyt><)
procedimientos elaborados para tales fines, en que las mercancías se
encuentren a disposición del funcionario aduanero autorizado que
realizará dicha verificación, salvo que por una causa extraordinaria y
de acuerdo a las características y naturaleza de las mercancías, 1
autoridad aduanera requiera un plazo mayor.
Párrafo II: Mediante reglamento podrá establecerse las condiciones y
requisitos para que un importador o exportador se beneficie de una
verificación física en sus instalaciones.
Párrafo III: Para las mercancías de las zonas francas, la verificación
física se realizará en sus instalaciones cuando corresponda.
Párrafo IV: En el caso de las exportaciones, cuando no proceda el
examen físico, es obligación del exportador o declarante correlacionar
en el sistema aduanero, el número de los sellos colocados al
contenedor o unidad de transporte o las informaciones de los
dispositivos electrónicos de seguridad, cuando corresponda.

[Decreto 755-22, art. 103] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 103 — Visita de inspección — part 1 — page 46 — decreto-755-22.pdf
ARTÍCULO 103. Visita de inspección. Una vez que la Aduana haya recibido la transmisión de
los documentos e informaciones exigióles en la ley y el presente Reglamento, realizará la
validación correspondiente, comunicará al transportista si realizará la visita de inspección a los
medios de transporte que ingresen al territorio nacional, de conformidad con los criterios de
análisis de riesgo, o atendiendo a la naturaleza de las mercancías transportadas lo ameriten.

[Decreto 755-22, art. 75] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 75 — Verificación o reconocimiento de las mercancías — part 1 — page 34 — decreto-755-22.pdf
ARTÍCULO 75. Verificación o reconocimiento de las mercancías. Para la verificación o
reconocimiento físico de las mercancías se requerirá la presencia del importador, consignatario o
exportador para que asistan personalmente o por medio de un apoderado o representante a dicho
proceso. Dicha notificación deberá ser realizada dentro de un (1) día hábil de haberse seleccionado
la carga por medio del sistema informático de la DGA. Al notificar, se deberá tener constancia de
Ííáí^
recibo, hora y fecha en que fue recibida. La fecha y hora de la verificación se determinará de
acuerdo con el programa o calendario de inspección.
PÁRRAFO. En caso de que el importador, consignatario, exportador o su representante no
comparezca al reconocimiento de la mercancía la DGA procederá con el proceso de verificación,
concluido el mismo, les notificará el resultado.

[Ley 168-21, art. 224] Ley 168-21 de Aduanas — Artículo 224 — Procedimiento y requisitos para la verificación, afor o inspección — part 1 — page 137 — ley-168-21.pdf
Articulo 224.- Procedimiento y requisitos para la verificación, afor
o inspección. La verificación, aforo o inspección es una operación )-j
única que comprende desde la designación del funcionario aduanero que
debe realizarla, hasta el momento en que éste concluye la revisión de
la declaración, el examen físico de las mercancías, si procede, y su
liquidación, dejando registro en la Aduana de sus actuaciones.
Párrafo I: Los actos que conforman la verificación, aforo o
inspección, incluyendo el reconocimiento físico de las mercancías, su
revisión documental o prescindencia de cualquier acto inmediato de
verificación, se deberán fijar mediante el uso de metodologías de
análisis de riesgo, sin perjuicio del ejercicio de los controles a
posteriori y permanentes a que está facultada la autoridad aduanera.
Párrafo II: Cuando proceda el aforo o la verificación física, esta
podrá realizarse mediante la inspección intrusiva o constatación
física de las mercancías o mediante cronológica de inspección no
intrusiva. i
Párrafo III: En el caso de las exportaciones, cuando no proceda el
examen físico, es obligación del exportador o declarante correlacionar,
en el sistema aduanero, el número de los sellos colocados al
contenedor o unidad de transporte o las informaciones de los
dispositivos electrónicos de seguridad, cuando corresponda.

[Ley 168-21, art. 227] Ley 168-21 de Aduanas — Artículo 227 — part 1 — page 139 — ley-168-21.pdf
Artículo 227.- Aforo o verificación física en las instalaciones del §r
exportador, en una zona primaria distinta de aquella de la Aduana de
salida o en un depósito. Cuando proceda la verificación física y la
misma fuera a realizarse en las instalaciones del exportador, en una
zona primaria distinta de aquella de la Aduana de salida o en un
depósito, el exportador, deberá coordinar con la administración de
Aduanas de salida o depósito donde se encuentren las mercancías y los
organismos paraaduaneros que correspondan según el tipo y naturaleza
de las mercancías, el día y la hora de la verificación, conforme al
protocolo de inspección conjunta.
```

</details>

<details>
<summary>Search 2: gastos apertura descarga inspeccion contenedor aduanas</summary>

```text
[Decreto 755-22, art. 112] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 112 — Criterios para la inspección de la descarga, de carga y de los lugares habilitados para la descarga — part 1 — page 50 — decreto-755-22.pdf
ARTÍCULO 112. Criterios para la inspección de la descarga, de carga y de los lugares
habilitados para la descarga. Para la inspección de la descarga y la carga de las mercancías y su
recepción, se utilizarán los criterios selectivos y aleatorios de control y fiscalización.
PÁRRAFO. Las mercancías se descargarán en los lugares establecidos para tales efectos, de
conformidad con la ley. Excepcionalmente, la autoridad aduanera podrá autorizar que las
mercancías se descarguen en otros lugares no habilitados, atendiendo a:
1) Su naturaleza, tales como plantas y animales vivos.
2) Su urgencia o justificación, tales como mercancías refrigeradas, vacunas, sueros y envíos de
socorro.
3) Su peligrosidad, tales como mercancías explosivas, corrosivas, inflamables y contaminantes.
4) Su carácter perecedero o de fácil descomposición, tales como flores, frutas y carnes frescas o
refrigeradas.
5) Por casos fortuitos o de fuerza mayor, debidamente justificados.

[Decreto 755-22, art. 113] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 113 — Descarga y carga de unidades de transporte y recepción de mercancías con intervención de funcionario aduanero — part 1 — page 50 — decreto-755-22.pdf
ARTÍCULO 113. Descarga y carga de unidades de transporte y recepción de mercancías con
intervención de funcionario aduanero. Cuando proceda la inspección de la descarga, carga o
recepción de mercancías con intervención de funcionario aduanero, esta se realizará sobre la base
de la información que contiene el manifiesto de carga.
PÁRRAFO. El funcionario designado para realizar la inspección dejará constancia de sus
actuaciones y registros en el formulario o acta que se establezca para tales efectos, especialmente
Íííí^
en lo relativo a las cantidades de unidades de transporte, mercancías o bultos descargados o
cargados, sus números de precinto de seguridad, las diferencias con el manifiesto de carga, hora y
fecha.

[Decreto 755-22, art. 106] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 106 — Datos adicionales del manifiesto de carga en tráfico marítimo y terrestre — part 1 — page 47 — decreto-755-22.pdf
ARTÍCULO 106. Datos adicionales del manifiesto de carga en tráfico marítimo y terrestre.
El manifiesto de carga en el tráfico marítimo y terrestre contendrá el código de identificación de
los contenedores que transporte, compuesto por un prefijo alfabético de cuatro letras, una parte
numérica de seis dígitos y un dígito verificador. Además, indicará la identificación de la unidad de
transporte comercial de carga que estará sujeta al pago de los derechos e impuestos
correspondientes.

[Decreto 755-22, art. 103] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 103 — Visita de inspección — part 1 — page 46 — decreto-755-22.pdf
ARTÍCULO 103. Visita de inspección. Una vez que la Aduana haya recibido la transmisión de
los documentos e informaciones exigióles en la ley y el presente Reglamento, realizará la
validación correspondiente, comunicará al transportista si realizará la visita de inspección a los
medios de transporte que ingresen al territorio nacional, de conformidad con los criterios de
análisis de riesgo, o atendiendo a la naturaleza de las mercancías transportadas lo ameriten.

[Decreto 755-22, art. 49] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 49 — Procedimiento de fiscalización a operadores de comercio exterior en sus instalaciones o fiscalización por visita de fiscalización — part 1 — page 24 — decreto-755-22.pdf
ARTÍCULO 49. Procedimiento de fiscalización a operadores de comercio exterior en sus
instalaciones o fiscalización por visita de fiscalización. Los órganos fiscalizadores, si lo
consideran de lugar, pueden proceder a realizar una visita de fiscalización a un operador aduanero
en sus instalaciones, sin necesidad de orden judicial. Dicha visita debe realizarse conforme a las
disposiciones que se indican en la Ley de Aduanas y en este Reglamento. De igual forma, se
pueden efectuar visitas de fiscalización posterior en las oficinas de agentes de aduanas o
representante, contables y otras de los operadores aduaneros y personas relacionadas.
PÁRRAFO. En los casos de establecimientos comerciales cerrados, así como cuando se trate del
domicilio particular del contribuyente o agente, se requerirá para su ingreso, una orden de
autorización a ingresar o allanamiento expedido por el órgano judicial competente.
```

</details>

<details>
<summary>Search 3: gastos de apertura descarga inspeccion aforo aduanas</summary>

```text
[Decreto 755-22, art. 112] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 112 — Criterios para la inspección de la descarga, de carga y de los lugares habilitados para la descarga — part 1 — page 50 — decreto-755-22.pdf
ARTÍCULO 112. Criterios para la inspección de la descarga, de carga y de los lugares
habilitados para la descarga. Para la inspección de la descarga y la carga de las mercancías y su
recepción, se utilizarán los criterios selectivos y aleatorios de control y fiscalización.
PÁRRAFO. Las mercancías se descargarán en los lugares establecidos para tales efectos, de
conformidad con la ley. Excepcionalmente, la autoridad aduanera podrá autorizar que las
mercancías se descarguen en otros lugares no habilitados, atendiendo a:
1) Su naturaleza, tales como plantas y animales vivos.
2) Su urgencia o justificación, tales como mercancías refrigeradas, vacunas, sueros y envíos de
socorro.
3) Su peligrosidad, tales como mercancías explosivas, corrosivas, inflamables y contaminantes.
4) Su carácter perecedero o de fácil descomposición, tales como flores, frutas y carnes frescas o
refrigeradas.
5) Por casos fortuitos o de fuerza mayor, debidamente justificados.

[Ley 168-21, art. 236] Ley 168-21 de Aduanas — Artículo 236 — Aprobación del resultado de inspección — part 1 — page 143 — ley-168-21.pdf
Artículo 236.- Aprobación del resultado de inspección. La Aduana
aprobará el resultado de inspección en los siguientes casos:
Lytí>
1) Cuando proceda aforo documental y se establezca la conformidad
entre lo declarado y los documentos que sustentan la declaración;
2) Cuando proceda verificación física y no se encontraren diferencias
entre la información declarada y el resultado de la inspección; y,
3) Cuando la Aduana detecte las diferencias surgidas del aforo y
registre el resultado de inspección, sin perjuicio de las sanciones
que correspondan como consecuencia de las faltas cometidas. tt

[Decreto 755-22, art. 113] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 113 — Descarga y carga de unidades de transporte y recepción de mercancías con intervención de funcionario aduanero — part 1 — page 50 — decreto-755-22.pdf
ARTÍCULO 113. Descarga y carga de unidades de transporte y recepción de mercancías con
intervención de funcionario aduanero. Cuando proceda la inspección de la descarga, carga o
recepción de mercancías con intervención de funcionario aduanero, esta se realizará sobre la base
de la información que contiene el manifiesto de carga.
PÁRRAFO. El funcionario designado para realizar la inspección dejará constancia de sus
actuaciones y registros en el formulario o acta que se establezca para tales efectos, especialmente
Íííí^
en lo relativo a las cantidades de unidades de transporte, mercancías o bultos descargados o
cargados, sus números de precinto de seguridad, las diferencias con el manifiesto de carga, hora y
fecha.

[Ley 168-21, art. 229] Ley 168-21 de Aduanas — Artículo 229 — Verificación, aforo o inspección documental — part 1 — page 140 — ley-168-21.pdf
Artículo 229.- Verificación, aforo o inspección documental. La
revisión documental consistirá en el análisis, por parte del
funcionario autorizado, de la información declarada y su cotejo con
los documentos que sustentan la declaración de mercancías y demás
informaciones que se soliciten al declarante o su representante y que
consten en los archivos o base de datos del servicio aduanero.
Se deberá revisar la información contenida en la declaración, en ^^~~
relación con los siguientes aspectos:
<y
1) Régimen aduanero seleccionado;
2) Datos de los operadores económicos registrados en dicha
declaración: Importador, exportador, agente de Aduana y transportista,
cuando corresponda;
3) Descripción de la mercancía solicitada a despacho;
4) Clasificación arancelaria de la mercancía;
<-W
5) Valoración de la mercancía;
6) Comprobación del origen de la mercancía;
7) Valor flete y seguro;
8) Liquidación de los derechos y gravámenes aplicables, multas y
recargos, o de los que pudieran estar exentas; y,
9) Cualquier otra que disponga esta ley y su reglamento.

[Ley 168-21, art. 90] Ley 168-21 de Aduanas — Artículo 90 — Verificación aforo o inspección de las mercancías — part 1 — page 78 — ley-168-21.pdf
Artículo 90.- Verificación aforo o inspección de las mercancías. Aforo
es la operación aduanera mediante la cual el servicio de Aduanas, a
través de funcionarios expresamente designados, revisa la declaración
y los documentos que la avalan e inspeccionan o examinan físicamente
la mercancía, cuando esto último proceda, para establecer si su
descripción, clasificación arancelaria, valoración y demás aspectos
referidos a los elementos que conforman la obligación tributaria
aduanera corresponden a lo declarado, con la finalidad de concluir con
la cuantificación (liquidación) de dicha obligación.
Párrafo I: En el caso de que Aduanas requiera la verificación o
Lr&
reconocimiento de las mercancías deberá citar dentro de un plazo
razonable al importador o consignatario o al exportador para que
asistan personalmente o por medio de apoderado a dicho reconocimiento.
Párrafo II: El servicio de Aduanas procurará efectuar el
reconocimiento juntamente con las demás autoridades para aduaneras y
en forma expedita, para lo cual podrá no haber inspección física
exhaustiva. Tendrán prioridad en la inspección los animales vivos, la;
mercancías perecederas, así como los envíos urgentes y de socorro.
V*
```

</details>

---

## q20 · unanswerable

**Question**

> Si necesitamos entregar urgentemente mercancía para la apertura de una tienda de un cliente, pero existe un problema de documentación con otro producto dentro del mismo contenedor, ¿podemos solicitar el levante parcial de la mercancía que está correctamente documentada?

**Reference answer**

> No puedo responder a esta pregunta con los documentos disponibles. Consulte a su agente de aduanas.

**Agent's answer**

> No cubierto por los documentos: solicitud de levante parcial o fraccionado de mercancías dentro de un mismo contenedor por problemas de documentación de otro producto. Consulte a su agente de aduanas.

**Passages retrieved** (2 searches, 10 passages)

<details>
<summary>Search 1: Si necesitamos entregar urgentemente mercancía para la apertura de una tienda de un cliente, pero existe un problema de documentación con otro producto dentro del mismo contenedor, ¿podemos solicitar el levante parcial de la mercancía que está correctamente documentada?</summary>

```text
[Decreto 755-22, art. 174] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 174 — Cumplimiento de formalidades en el levante de las mercancías o entrega a los interesados — part 1 — page 84 — decreto-755-22.pdf
ARTÍCULO 174. Cumplimiento de formalidades en el levante de las mercancías o entrega a
los interesados. El levante de las mercancías que se encuentran bajo la potestad de la Aduana se
realizará dentro de un plazo de veinticuatro (24) horas de la recepción legal del medio de
transporte, siempre que se hayan cumplido las formalidades establecidas en las leyes aplicables al
efecto, y luego de eancelados los tributos correspondientes.
PÁRRAFO I. La Aduana no podrá garantizar el levante dentro del plazo de veinticuatro (24) horas
contadas a partir de la recepción legal del medio de transporte en los siguientes casos:
ím
1) Para las mercancías sujetas a inspección física por alto riesgo.
2) Cuando sea necesario comprobar su inocuidad o la obtención de los permisos necesarios por
parte de la autoridad paraaduanera correspondiente.
3) Para comprobar los requisitos de aplicación de una exoneración.
4) Cuando sea necesario agotar un proceso de comprobación para validar cualquiera de los
elementos necesarios para la determinación de la obligación tributaria aduanera.
5) En caso de que se inicie un procedimiento administrativo sancionador por la comisión de una
falta tributaria o no tributaria,
6) Cuando no se haya cumplido o garantizado el pago de la obligación tributaria aduanera.
7) Cuando no proeeda la liberación de la mercancía mediante constitución de garantía en los casos
expresamente establecidos en este Reglamento.
8) En el caso de que el operador aduanero no cumpla dentro de los plazos establecidos con la
presentación de las informaciones y documentos requeridos para el despacho.
9) Mercancías presuntamente infractoras de derechos de propiedad intelectual.
10) Ejercicio de la prenda aduanera o una medida provisional o cautelar conforme la Ley núm.
168-21 y sus reglamentos.
PÁRRAFO II. En los casos de mercancías declaradas a regímenes especiales suspensivos o
liberatorios, asi como las exoneradas de derechos e impuestos, total o parcial, el levante de las
mercancías será autorizado cuando el importador o sujeto pasivo haya aportado a satisfacción de
la Administración de Aduanas, las resoluciones, licencias o permisos dictados por los entes u
órganos administrativos competentes y haya cumplido con las formalidades y requisitos
correspondientes.

[Ley 168-21, art. 239] Ley 168-21 de Aduanas — Artículo 239 — Cumplimiento de formalidades — part 1 — page 145 — ley-168-21.pdf
Artículo 239.- Cumplimiento de formalidades. El levante de las
mercancías que se encuentran bajo la potestad de la Aduana, sólo podrá
efectuarse una vez que se hayan cumplido las formalidades establecidas
en las leyes aplicables al efecto, y luego de cancelados los derechos, ^
impuestos, tasas y demás gravámenes, cuando corresponda, o garantizado
el pago de los mismos en los casos en que proceda. La liberación de
tributos no exime del cumplimiento de las formalidades establecidas en
¿V
la ley.
Párrafo: La entrega de las mercancías, con posterioridad a la
autorización del levante, la realizará el agente naviero
transportista o porteador, depositario, operador portuario,
aeroportuario u otro operador autorizado que las tenga bajo su
custodia y control, al importador, consignatario, dueño o sus
3yhS
representantes, previo cumplimiento de las formalidades prevista en
esta ley y su reglamento de aplicación.

[Ley 168-21, art. 240] Ley 168-21 de Aduanas — Artículo 240 — Plazo para el levante de las mercancías — part 1 — page 145 — ley-168-21.pdf
Artículo 240.- Plazo para el levante de las mercancías. El levante de .
las mercancías se realizará en un plazo no mayor de veinticuatro (24)
horas contadas a partir de la llegada de las mismas, siempre que el
declarante, consignatario o importador, cumpla con todas las
formalidades establecidas en esta ley y cualquier otra ley especial
vinculada al despacho aduanero.

[Ley 168-21, art. 95] Ley 168-21 de Aduanas — Artículo 95 — Levante de las mercancías — part 1 — page 80 — ley-168-21.pdf
Artículo 95.- Levante de las mercancías. Para el levante de las
mercancías, el importador o sujeto pasivo deberá haber pagado la
totalidad de los derechos e impuestos liquidados, salvo que esta ley
prevea la presentación de una garantía equivalente.

[Ley 168-21, art. 188] Ley 168-21 de Aduanas — Artículo 188 — Embarques con despachos parciales o fraccionados — part 1 — page 121 — ley-168-21.pdf
Artículo 188.- Embarques con despachos parciales o fraccionados. Una
declaración de exportación podrá amparar despachos parciales -o
fraccionados, siempre que estos se efectúen del mismo exportador a \in
único consignatario, que las mercancías coincidan en naturaleza
cantidad, y que los despachos se realicen dentro del plazo de veinte
(20) días de realizada la declaración. Transcurrido dicho plazo y si
las mercancías no hubieran sido embarcadas y despachadas en su
totalidad, el declarante deberá solicitar a la DGA, en un plazo no
mayor de dos (2) días hábiles, la corrección de la declaración,
excluyendo las mercancías no despachadas, bajo pena de que pierda el
beneficio de realizar despachos parciales con posterioridad, de no
presentar una prueba fundada sobre la imposibilidad material de
realizar dicha exportación.
```

</details>

<details>
<summary>Search 2: despacho parcial importacion levante parcial</summary>

```text
[Ley 168-21, art. 188] Ley 168-21 de Aduanas — Artículo 188 — Embarques con despachos parciales o fraccionados — part 1 — page 121 — ley-168-21.pdf
Artículo 188.- Embarques con despachos parciales o fraccionados. Una
declaración de exportación podrá amparar despachos parciales -o
fraccionados, siempre que estos se efectúen del mismo exportador a \in
único consignatario, que las mercancías coincidan en naturaleza
cantidad, y que los despachos se realicen dentro del plazo de veinte
(20) días de realizada la declaración. Transcurrido dicho plazo y si
las mercancías no hubieran sido embarcadas y despachadas en su
totalidad, el declarante deberá solicitar a la DGA, en un plazo no
mayor de dos (2) días hábiles, la corrección de la declaración,
excluyendo las mercancías no despachadas, bajo pena de que pierda el
beneficio de realizar despachos parciales con posterioridad, de no
presentar una prueba fundada sobre la imposibilidad material de
realizar dicha exportación.

[Decreto 755-22, art. 138] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 138 — Embarques con despachos parciales o fraccionados — part 1 — page 59 — decreto-755-22.pdf
ARTICULO 138. Embarques con despachos parciales o fraccionados. Para los efectos del
artículo 188 de la Ley de Aduanas, la Administración de Aduanas correspondiente, podrá autorizar
despachos parciales o fraccionados cuando se trate de maquinarias, aparatos o mercancías que por
su volumen o naturaleza requieran de varios envíos, o por la falta o indisponibilidad de espacio en
los medios de transporte, cumpliendo además con las condiciones establecidas en el artículo 188
delaLeynúm. 168-21.

[Decreto 755-22, art. 212] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 212 — part 1 — page 96 — decreto-755-22.pdf
ARTICULO 212. Si no corresponde revisión, la Aduana autorizará el levante de los envios
después que la empresa de transporte expreso internacional haya efectuado el pago de los
impuestos, se hayan garantizados los mismos (cuando proceda) o la empresa se beneficie de la
postergación de los derechos e impuestos posterior al levante.

[Ley 168-21, art. 95] Ley 168-21 de Aduanas — Artículo 95 — Levante de las mercancías — part 1 — page 80 — ley-168-21.pdf
Artículo 95.- Levante de las mercancías. Para el levante de las
mercancías, el importador o sujeto pasivo deberá haber pagado la
totalidad de los derechos e impuestos liquidados, salvo que esta ley
prevea la presentación de una garantía equivalente.

[Decreto 755-22, art. 174] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 174 — Cumplimiento de formalidades en el levante de las mercancías o entrega a los interesados — part 1 — page 84 — decreto-755-22.pdf
ARTÍCULO 174. Cumplimiento de formalidades en el levante de las mercancías o entrega a
los interesados. El levante de las mercancías que se encuentran bajo la potestad de la Aduana se
realizará dentro de un plazo de veinticuatro (24) horas de la recepción legal del medio de
transporte, siempre que se hayan cumplido las formalidades establecidas en las leyes aplicables al
efecto, y luego de eancelados los tributos correspondientes.
PÁRRAFO I. La Aduana no podrá garantizar el levante dentro del plazo de veinticuatro (24) horas
contadas a partir de la recepción legal del medio de transporte en los siguientes casos:
ím
1) Para las mercancías sujetas a inspección física por alto riesgo.
2) Cuando sea necesario comprobar su inocuidad o la obtención de los permisos necesarios por
parte de la autoridad paraaduanera correspondiente.
3) Para comprobar los requisitos de aplicación de una exoneración.
4) Cuando sea necesario agotar un proceso de comprobación para validar cualquiera de los
elementos necesarios para la determinación de la obligación tributaria aduanera.
5) En caso de que se inicie un procedimiento administrativo sancionador por la comisión de una
falta tributaria o no tributaria,
6) Cuando no se haya cumplido o garantizado el pago de la obligación tributaria aduanera.
7) Cuando no proeeda la liberación de la mercancía mediante constitución de garantía en los casos
expresamente establecidos en este Reglamento.
8) En el caso de que el operador aduanero no cumpla dentro de los plazos establecidos con la
presentación de las informaciones y documentos requeridos para el despacho.
9) Mercancías presuntamente infractoras de derechos de propiedad intelectual.
10) Ejercicio de la prenda aduanera o una medida provisional o cautelar conforme la Ley núm.
168-21 y sus reglamentos.
PÁRRAFO II. En los casos de mercancías declaradas a regímenes especiales suspensivos o
liberatorios, asi como las exoneradas de derechos e impuestos, total o parcial, el levante de las
mercancías será autorizado cuando el importador o sujeto pasivo haya aportado a satisfacción de
la Administración de Aduanas, las resoluciones, licencias o permisos dictados por los entes u
órganos administrativos competentes y haya cumplido con las formalidades y requisitos
correspondientes.
```

</details>

---

## q23 · unanswerable

**Question**

> Si Aduanas utiliza valores de referencia para ajustar el valor de una mercancía, ¿está obligada a informarnos de dónde obtiene esos valores y cómo los determina?

**Reference answer**

> No puedo responder a esta pregunta con los documentos disponibles. Consulte a su agente de aduanas.

**Agent's answer**

> No puedo responder a esta pregunta con los documentos disponibles. Consulte a su agente de aduanas.

**Passages retrieved** (2 searches, 10 passages)

<details>
<summary>Search 1: Si Aduanas utiliza valores de referencia para ajustar el valor de una mercancía, ¿está obligada a informarnos de dónde obtiene esos valores y cómo los determina?</summary>

```text
[Decreto 755-22, art. 65] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 65 — Dudas y hallazgos sobre el valor detectado en el curso de una fiscalización aduanera — part 1 — page 32 — decreto-755-22.pdf
ARTÍCULO 65. Dudas y hallazgos sobre el valor detectado en el curso de una fiscalización
aduanera. Si en el marco del desarrollo de un procedimiento de fiscalización los órganos
fiscalizadores poseen dudas sobre el valor declarado, deberán iniciar el procedimiento de duda
razonable instaurado a tales efectos, el cual constituye un presupuesto procesal necesario para
revisar, ajustar o negar el valor de transacción.

[Ley 168-21, art. 316] Ley 168-21 de Aduanas — Artículo 316 — Valor aduanero — part 1 — page 178 — ley-168-21.pdf
Artículo 316.- Valor aduanero. En la guía aérea de envíos de entrega
rápida de la empresa de servicios de entrega rápida, el embarcador o
consignante deberá declarar el contenido y valor en Aduanas del envío,
los cuales pueden ser aceptados por la Aduana para efecto de comprobar
la correcta categoría donde fuera relevante y para el cálculo o
exención de derechos e impuestos.
Párrafo: En caso de no admitirse o no existir la factura, se aplicarán
las disposiciones del reglamento sobre valoración de las mercancías.

[Ley 168-21, art. 4] Ley 168-21 de Aduanas — Artículo 4 — Definiciones — part 87 — page 8 — ley-168-21.pdf
87) Valoración en Aduanas: Es el procedimiento aduanero aplicado para
determinar el valor en Aduanas de las mercancías importadas.

[Ley 168-21, art. 80] Ley 168-21 de Aduanas — Artículo 80 — Base imponible y su determinación — part 1 — page 74 — ley-168-21.pdf
Artículo 80.- Base imponible y su determinación. La base imponible en i
la determinación de los tributos aduaneros será la que disponga la C
legislación nacional.
r'C
Párrafo I: Para los impuestos ad valorem se determinará conforme a los
métodos establecidos en el Artículo VII sobre el Acuerdo del Valor de
la OMC, así como los elementos cuantitativos previstos en la
legislación nacional.
Lfb)
Párrafo II: Para el cálculo de la base imponible, los valores
expresados en moneda extranjera serán convertidos a moneda nacional,
al tipo de cambio oficial de venta determinado por el Banco Central
de la República Dominicana, de acuerdo a información del mercado
cambiario vigente a la fecha en que surja el hecho generador previsto
en la ley.

[Decreto 755-22, art. 84] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 84 — part 1 — page 38 — decreto-755-22.pdf
ARTÍCULO 84. Para establecer el monto y el tipo de la garantía a exigir se tomará en cuenta lo
siguiente:
1) El tipo de mercancía.
2) La carga tributaria a aplicarse.
3) El tipo y monto de sanciones a que pudiera estar sujeto el supuesto infractor, en los casos que
se inicie un procedimiento sancionador.
4) El nivel de riesgo, de conformidad con el sistema de riesgo.
PÁRRAFO 1. Los tipos de garantías pueden ser instrumentos financieros autorizados por la
autoridad competente depositados o consignados a favor de la Aduanas, garantías bancarias
emitidas por un intermediario financiero autorizado por la Superintendencia de Bancos, carta
compromiso del operador en los casos de operadores confiables, fianzas expedidas por una
compañía de seguros con licencia vigente emitida por la Superintendencia de Seguros, garantías
reales o personales.
PÁRRAFO II. El sistema de riesgo de la DGA generará los parámetros objetivos para la exigencia
del tipo de garantías a aplicar. En cuanto al monto de la garantía, la misma deberá cubrir siempre
el importe de los tributos a que haya lugar y en aquellos casos donde exista una investigación,
discusión, controversia o impugnación de algún elemento para la determinación de la obligación
tributaria aduanera, la garantía deberá cubrir, por lo menos, la diferencia de los tributos.
```

</details>

<details>
<summary>Search 2: valores de referencia aduanas duda razonable fuente</summary>

```text
[Decreto 755-22, art. 65] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 65 — Dudas y hallazgos sobre el valor detectado en el curso de una fiscalización aduanera — part 1 — page 32 — decreto-755-22.pdf
ARTÍCULO 65. Dudas y hallazgos sobre el valor detectado en el curso de una fiscalización
aduanera. Si en el marco del desarrollo de un procedimiento de fiscalización los órganos
fiscalizadores poseen dudas sobre el valor declarado, deberán iniciar el procedimiento de duda
razonable instaurado a tales efectos, el cual constituye un presupuesto procesal necesario para
revisar, ajustar o negar el valor de transacción.

[Decreto 755-22, art. 42] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 42 — Antecedentes, actuaciones previas e inicio de la fiscalización aduanera — part 1 — page 21 — decreto-755-22.pdf
ARTÍCULO 42. Antecedentes, actuaciones previas e inicio de la fiscalización aduanera. Con
arreglo al debido procedimiento administrativo y tributario, el procedimiento de fiscalización se
impulsará e iniciará de oficio por los órganos fiscalizadores designados a tales efectos, pudiendo
ser el resultado y tener como antecedentes los siguientes hechos:
1) Por el ejercicio de la facultad indelegable de revisión y control que le es inherente a la DGA.
2) Por la programación y planificación de fiscalizaciones aduaneras a los sujetos a fiscalizar,
realizada en base a la gestión de indicadores de riesgos, lineamientos, informaciones de
inteligencia y alertas emanadas del sistema informático de la aduana.
3) Por haber mediado una notificación, denuncia o solicitud de un órgano paraaduanero u otro
órgano o ente de la Administración pública o de una aduana extranjera que haya tenido
conocimiento de hechos o informaciones que pudieran ameritar acciones de verificación y
supervisión.
4) Por haber mediado una denuncia de terceros o particulares, en cuyo caso debe ser formulada
de manera verbal o por escrito, identificando al denunciante o no, indicando hechos concretos
y los presuntos responsables. El denunciante no tiene calidad de parte en el eventual
procedimiento de fiscalización aduanera que pudiera iniciarse. La presentación de una
denuncia faculta a practicar las diligencias preliminares necesarias y, una vez comprobada su
verosimilitud, a iniciar de oficio la respectiva fiscalización.

[Ley 168-21, art. 371] Ley 168-21 de Aduanas — Artículo 371 — Información oral o escrita de carácter fraudulento — part 1 — page 206 — ley-168-21.pdf
Artículo 371.- Información oral o escrita de carácter fraudulento.
Será sancionada la persona física o jurídica, con una multa del doble
del valor de las mercancías, quien por cualquier medio suministre k^
alguna información oral o escrita de carácter fraudulento, de igual
forma quienes a su vez incurran en la presentación de facturas o
documentos de importación y exportación falsos, podrán ser pasibles de
esta falta, la cual podrá incrementarse en un 50% del valor adicional \/i
de la penalidad, cuando exista una actitud reincidente en este £V
comportamiento, en un plazo no menor de un (1) año, posterior al
primer hallazgo efectuado por la autoridad aduanera correspondiente.
(-ybS

[Ley 168-21, art. 88] Ley 168-21 de Aduanas — Artículo 88 — Monto prudencial — part 1 — page 77 — ley-168-21.pdf
Artículo 88.- Monto prudencial. Las mercancías amparadas en regímenes
aduaneros especiales u operaciones aduaneras, que estén fuera de zona
primaria y al momento de ser requeridas por Aduanas, éstas no se
encuentren, se hubieren destruido, ocultado o imposibilitado su
(A
inspección mediante ardid, simulación o cualquier otro medio
fraudulento, o no estén disponibles los elementos necesarios para
determinar fehacientemente la obligación tributaria aduanera, la
autoridad aduanera determinará, cumpliendo el debido procedimiento
administrativo, el monto prudencial de los tributos sobre la base de >?^-_
la información disponible.

[Ley 168-21, art. 230] Ley 168-21 de Aduanas — Artículo 230 — Determinación de origen preferencial y no preferencial — part 1 — page 141 — ley-168-21.pdf
Artículo 230.- Determinación de origen preferencial y no preferencial.
El origen de las mercancías se podrá determinar para efectos
preferenciales arancelarios, no preferenciales, aplicación impuestos
compensatorios, salvaguardas, cupos y para cualquiera otra medida que
algún acuerdo comercial o decreto establezca.
Párrafo: El origen podrá corresponder a uno o más países, o a una zona
o territorio geográfico determinado.
1>
```

</details>

---

## q24 · unanswerable

**Question**

> Cuando una inspección genera sobrecostos para el importador y no se detecta ninguna irregularidad, ¿existe algún mecanismo legal para reclamar esos gastos?

**Reference answer**

> No puedo responder a esta pregunta con los documentos disponibles. Consulte a su agente de aduanas.

**Agent's answer**

> No puedo responder a esta pregunta con los documentos disponibles. Consulte a su agente de aduanas.

**Passages retrieved** (2 searches, 10 passages)

<details>
<summary>Search 1: Cuando una inspección genera sobrecostos para el importador y no se detecta ninguna irregularidad, ¿existe algún mecanismo legal para reclamar esos gastos?</summary>

```text
[Ley 168-21, art. 236] Ley 168-21 de Aduanas — Artículo 236 — Aprobación del resultado de inspección — part 1 — page 143 — ley-168-21.pdf
Artículo 236.- Aprobación del resultado de inspección. La Aduana
aprobará el resultado de inspección en los siguientes casos:
Lytí>
1) Cuando proceda aforo documental y se establezca la conformidad
entre lo declarado y los documentos que sustentan la declaración;
2) Cuando proceda verificación física y no se encontraren diferencias
entre la información declarada y el resultado de la inspección; y,
3) Cuando la Aduana detecte las diferencias surgidas del aforo y
registre el resultado de inspección, sin perjuicio de las sanciones
que correspondan como consecuencia de las faltas cometidas. tt

[Decreto 755-22, art. 65] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 65 — Dudas y hallazgos sobre el valor detectado en el curso de una fiscalización aduanera — part 1 — page 32 — decreto-755-22.pdf
ARTÍCULO 65. Dudas y hallazgos sobre el valor detectado en el curso de una fiscalización
aduanera. Si en el marco del desarrollo de un procedimiento de fiscalización los órganos
fiscalizadores poseen dudas sobre el valor declarado, deberán iniciar el procedimiento de duda
razonable instaurado a tales efectos, el cual constituye un presupuesto procesal necesario para
revisar, ajustar o negar el valor de transacción.

[Ley 168-21, art. 49] Ley 168-21 de Aduanas — Artículo 49 — Derecho de repetición — part 1 — page 57 — ley-168-21.pdf
Artículo 49.- Derecho de repetición. Cuando la causa de la multa no
sea imputable a su agencia, tendrá derecho a repetir en contra de sus
mandantes. El operador que realice el pago de tributos, intereses,
multas y demás recargos por cuenta de su mandante se subrogará frente A
a él, por las sumas pagadas. Para este efecto, la certificación de
pago expedida por la autoridad aduanera tendrá el carácter de título
ejecutorio.

[Ley 168-21, art. 97] Ley 168-21 de Aduanas — Artículo 97 — De los cargos y reembolsos — part 1 — page 80 — ley-168-21.pdf
Artículo 97.- De los cargos y reembolsos. Si después de realizado el /
pago o la aplicación de cualquier modo de extinción de la obligación
tributaria aduanera, la Aduana detectare, como consecuencia de una
revisión realizada dentro del plazo de prescripción establecido en
esta ley, que se pagaron impuestos y derechos menores a los que
correspondería pagar, se formulará un cargo por la diferencia, sin
perjuicio de la aplicación de las sanciones que sean procedentes de
acuerdo a la presente ley.
Párrafo I: También se reembolsarán, previa solicitud del sujeto
pasivo, dentro del plazo de prescripción establecido en esta ley, los
derechos e impuestos que hayan sido cobrados de más, por error de
aforo, de cálculo o de cualquier otra naturaleza que sea debidamente
comprobada.
Párrafo II: Cuando se trate de casos en los que no se solicitó
tratamiento arancelario preferencial, respecto a mercancías que
demuestren ser originarias de algún país o región con los que la
República Dominicana tenga suscrito un Acuerdo Comercial, el plazo
para el reembolso se regirá por lo establecido en esta ley, salvo que
en el Acuerdo de que se trate disponga lo contrario.
/5

[Decreto 755-22, art. 49] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 49 — Procedimiento de fiscalización a operadores de comercio exterior en sus instalaciones o fiscalización por visita de fiscalización — part 1 — page 24 — decreto-755-22.pdf
ARTÍCULO 49. Procedimiento de fiscalización a operadores de comercio exterior en sus
instalaciones o fiscalización por visita de fiscalización. Los órganos fiscalizadores, si lo
consideran de lugar, pueden proceder a realizar una visita de fiscalización a un operador aduanero
en sus instalaciones, sin necesidad de orden judicial. Dicha visita debe realizarse conforme a las
disposiciones que se indican en la Ley de Aduanas y en este Reglamento. De igual forma, se
pueden efectuar visitas de fiscalización posterior en las oficinas de agentes de aduanas o
representante, contables y otras de los operadores aduaneros y personas relacionadas.
PÁRRAFO. En los casos de establecimientos comerciales cerrados, así como cuando se trate del
domicilio particular del contribuyente o agente, se requerirá para su ingreso, una orden de
autorización a ingresar o allanamiento expedido por el órgano judicial competente.
```

</details>

<details>
<summary>Search 2: gastos inspección reclamar perjuicios costos aduana</summary>

```text
[Decreto 755-22, art. 168] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 168 — Solicitud de rectificación por tratarse de mercancías averiadas — part 1 — page 83 — decreto-755-22.pdf
ARTÍCULO 168. Solicitud de rectificación por tratarse de mercancías averiadas. La solicitud
de reetificación por mercancías averiadas deberá realizarse ante la Administraeión aduanera en el
plazo de cinco (5) días hábiles contados a partir de la autorización del levante de estas. En dado
caso, se seguirá el mismo procedimiento establecido en este Reglamento para las mercaneias
averiadas que se detecten en zona primaria. Todos los gastos en que se incurran por concepto del
servicio que brinde la Administración aduanera para confirmar la averia correrán por cuenta del
declarante.

[Ley 168-21, art. 236] Ley 168-21 de Aduanas — Artículo 236 — Aprobación del resultado de inspección — part 1 — page 143 — ley-168-21.pdf
Artículo 236.- Aprobación del resultado de inspección. La Aduana
aprobará el resultado de inspección en los siguientes casos:
Lytí>
1) Cuando proceda aforo documental y se establezca la conformidad
entre lo declarado y los documentos que sustentan la declaración;
2) Cuando proceda verificación física y no se encontraren diferencias
entre la información declarada y el resultado de la inspección; y,
3) Cuando la Aduana detecte las diferencias surgidas del aforo y
registre el resultado de inspección, sin perjuicio de las sanciones
que correspondan como consecuencia de las faltas cometidas. tt

[Decreto 755-22, art. 135] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 135 — Momento de estimación de avería — part 1 — page 58 — decreto-755-22.pdf
ARTÍCULO 135. Momento de estimación de avería. La reclamación por avería debe realizarse
a más tardar al momento del reconocimiento físico de las mercancías. Luego del despacho de las
mercancías no se permiten reclamaciones por avería, salvo que no hayan sido inspeccionadas
físicamente y que se pueda demostrar, sin lugar a dudas, que la avería se produjo previo al levante
de la mercancía.

[Decreto 755-22, art. 136] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 136 — Condiciones para reclamación por avería posterior al levante de las mercancías — part 1 — page 58 — decreto-755-22.pdf
ARTÍCULO 136. Condiciones para reclamación por avería posterior al levante de las
mercancías. El consignatario tendrá un plazo de cinco (5) días calendario a partir del levante de
las mercaneías para solieitar la estimación de la avería. Constituye un requisito indispensable que
las mercancías no hayan sido sometidas a un proceso de transformación, reparación o utilizadas,
salvo que la utilización de las mercancías haya sido necesaria para constatar su avería.
PÁRRAFO. La Aduana conformará la comisión correspondiente, procederá a verificar las
mercancías en las instalaciones del consignatario y los hechos circunstanciados del caso.
/íá^

[Decreto 755-22, art. 134] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 134 — Comisión para estimación de averias y mermas — part 1 — page 57 — decreto-755-22.pdf
ARTÍCULO 134. Comisión para estimación de averias y mermas. La estimación de las averias
debe ser solicitada por el importador, consignatario o su representante, o realizada de oficio por la
Administración dé Aduanas, para lo cual se conformará una comisión compuesta por el
importador, consignatario o su representante, el operador portuario, aeroportuario o de los pasos
fronterizos la Administración Aduanera, quien la presidirá, y un representante del organismo
paraaduanero que corresponda, según el tipo y naturaleza de las mercancías, y en casos que lo
ameriten, peritos especializados.
PÁRRAFO 1. La Administración de Aduanas solicitará los detalles relacionados al momento
estimado de cuando aconteció la averia, requiriendo al operador portuario, aeroportuario y paso
fronterizo, los videos, informaciones y declaraciones de su personal cuando asi el easo lo amerite.
ffi
ííáí^
De igual forma, se tomará en cuenta el reporte de finalización de la descarga emitido por el
transportista.
PÁRRAFO II. Concluida la inspección, la Aduana emitirá, junto con el resultado de inspección,
un informe con la estimación de la avería, firmado por la comisión evaluadora. En caso de que un
miembro de la comisión se negare a firmar o tuviera un criterio distinto al de la autoridad aduanera,
esto se hará constar en dicho informe. La Aduana procederá, conforme el articulo 176 de la Ley
núm. 168-21, rebajando proporcionalmente los derechos e impuestos a pagar por las mercancías
averiadas cuando estas sobrepasen de un cinco por ciento (5 %).
PÁRRAFO III. En caso de que el consignatario haya pagado los derechos e impuestos previo a
la estimación de la avería o merma, el interesado tendrá derecho a la devolución de la proporción
correspondiente al monto de la estimación de la avería. En caso de que el consignatario no
estuviere conforme con la estimación realizada por la Aduana y la correspondiente rebaja
proporcional, podrá recurrir, en la forma y plazo que establece la ley y este Reglamento.
PÁRRAFO IV. Los métodos aplicables para la estimación de averías dependerán de la naturaleza
de la mercancía. Para estimar el nivel de daño aduanas tomará en cuenta:
1) La opinión de peritos independientes, en los casos que corresponda.
2) La tasación que realice la compañía de seguros.
3) La deducción de los costos de las reparaciones o reconstrucción.
```

</details>

---

## q25 · single

**Question**

> ¿Puede Aduanas cambiar el criterio de clasificación arancelaria de un producto que llevamos años importando bajo la misma partida sin haber cambiado sus características?

**Reference answer**

> La autoridad aduanera puede cambiar de criterio respecto de una materia consultada; el nuevo criterio debe recogerse en una disposición publicada y surte efecto respecto de las mercancías no declaradas en la fecha de entrada en vigor. Los documentos no cubren: una regla específica para una clasificación mantenida durante años sin resolución anticipada.

**Agent's answer**

> Sí, la Autoridad Aduanera puede cambiar de criterio respecto a una materia consultada, pero dicho cambio debe recogerse en una disposición publicada y solo surtirá efecto respecto de todas las mercancías no declaradas a la fecha de su entrada en vigor [Ley 168-21, art. 217].

**Passages retrieved** (2 searches, 10 passages)

<details>
<summary>Search 1: ¿Puede Aduanas cambiar el criterio de clasificación arancelaria de un producto que llevamos años importando bajo la misma partida sin haber cambiado sus características?</summary>

```text
[Ley 168-21, art. 217] Ley 168-21 de Aduanas — Artículo 217 — Carácter vinculante de las consultas anticipadas — part 1 — page 133 — ley-168-21.pdf
Artículo 217.- Carácter vinculante de las consultas anticipadas. La
respuesta a las consultas previas presentadas surtirá efectos
vinculantes para la Dirección General de Aduanas solo respecto al
consultante, salvo que hayan cambiado la ley, los hechos o
circunstancias que justifique esta respuesta.
UV¿S
Párrafo: La Autoridad Aduanera podrá cambiar de criterio respecto a
una materia consultada. Este nuevo criterio deberá recogerse en una
disposición publicada, que surtirá efecto respecto de todas las
mercancías no declaradas a la fecha de su entrada en vigor.

[Ley 168-21, art. 315] Ley 168-21 de Aduanas — Artículo 315 — Clasificación arancelaria — part 1 — page 178 — ley-168-21.pdf
Artículo 315.- Clasificación arancelaria. La empresa de servicios de
entrega rápida deberá realizar, en el manifiesto de carga expresa, la
clasificación de los envíos en base al valor en Aduanas declarado por
el remitente y podrá consignar el código arancelario de seis (6)
dígitos del envío, de acuerdo con la estructura arancelaria vigente, y
en base a la nomenclatura del Sistema Armonizado de Designación y
Codificación de Mercancías (SA).

[Ley 168-21, art. 212] Ley 168-21 de Aduanas — Artículo 212 — Resoluciones anticipadas — part 1 — page 131 — ley-168-21.pdf
Artículo 212.- Resoluciones anticipadas. Las resoluciones anticipadas
son actos previos de naturaleza vinculante, mediante las cuales la
autoridad aduanera competente resuelve consultas formuladas sobre:
1) Clasificación arancelaria;
2) Aplicación de los criterios de valoración aduanera, para un caso en
LYA$
particular, en conformidad con el Acuerdo relativo a la aplicación del
Artículo VII del Acuerdo General sobre Aranceles y Comercio GATT-OMC,
del 1994;
3) Aplicación de la devolución, suspensión u otro diferido c^e
aranceles aduaneros;
4) Origen preferencial de una mercancía de acuerdo con el tratado que
se invoque;
5) Marcado de país de origen;
6) Aplicación de cuotas;
7) Posibilidad de acogerse a un régimen aduanero especial; y,
8) Otras cuestiones que sean de interés de los usuarios del servicio
aduanero.

[Decreto 755-22, art. 162] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 162 — De las causales de rectificación a la declaración aduanera — part 1 — page 79 — decreto-755-22.pdf
ARTÍCULO 162. De las causales de rectificación a la declaración aduanera. Se podrá admitir
la rectificación de la declaración al amparo de lo establecido en la ley en los siguientes casos:
1) Cuando las mercancías hayan sido despachadas sin reconocimiento físico o a través de
inspección no intrusiva, y el declarante constate en su almacén o instalaciones, que recibió
mercancías de más o de menos de las consignadas en la factura comercial y declaradas.
2) Cuando las mercancías hayan sido despachadas sin reconocimiento fisieo o a través de
inspección no intrusiva y el declarante constate que no se encuentren conformes a las
condiciones pactadas en el contrato de compraventa intemacional de mercancías, o habiendo
sido objeto de reconocimiento físico, el consignatario detecte vicios ocultos o defectos en las
mercancías importadas imposibles de ser constatados en el proceso de aforo de mercancías y
que las hagan no conformes con el contrato de compraventa.
3) Cuando las mercancías resulten averiadas de conformidad con la ley y estas averías no se hayan
podido detectar en el proceso de reconocimiento físico de mercancías, o que las mercancías no
hayan sido objeto de dicho reconocimiento, siempre que se pueda comprobar que la avería se
produjo previo al levante.
4) Error en la descripción de la mercancía y en la apreciación de su marcado de origen que sea
relevante para su nacionalización, a solicitud del interesado.
5) Datos e información para rectificar cuando en zona primaria aduanera no se haya podido
realizar una inspección física exhaustiva, por tratarse de las características particulares de las
mercancías de las que se trate, ya sea carga sobredimensionada, que implique riesgo en su
manipulación para ser extraída total o parcialmente del contenedor o unidad de transporte de
que se trate.
6) Cuando se el importador o su representante debidamente autorizado haya detectado una
incorrecta clasificación arancelaria u origen posterior al levante, y no se haya podido detectar
en el proceso de reconocimiento físico de mercancías, o que las mercancías no hayan sido
objeto de dicho reconocimiento, siempre que, por la propia iniciativa del importador,
rm
consignatario o su representante debidamente autorizado, se haga del conocimiento a la DGA
el error objeto de rectificación.

[Decreto 755-22, art. 165] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 165 — Procedimiento, requisitos y plazo para solicitar la sustitución — part 1 — page 81 — decreto-755-22.pdf
ARTÍCULO 165. Procedimiento, requisitos y plazo para solicitar la sustitución. Cuando las
mercancías no estén eonformes con el contrato de compraventa, el consignatario tendrá cuarenta
y cinco (45) días calendario, a partir del levante de estas, para informar a la Administración
aduanera correspondiente esta circunstancia y solicitar acogerse al procedimiento de sustitución.
Esta solicitud de sustitución deberá contener los siguientes datos, documentos e informaeiones:
1) Especificación de los vicios ocultos que presentan las mereancias o las razones por las que
estas no están conforme con el contrato de compraventa internacional, con inclusión de los
argumentos, imágenes, documentos, peritajes, especificaciones técnicas correspondientes que
soporten la no conformidad, intercambios de correos con el proveedor y carta del proveedor
que garantice la sustitución o que admita la no confonnidad de las mercancías.
2) Descripción detallada de las mereancias importadas y de las mercancías que las sustituirán,
con las informaciones y características que permitan su identificación e individualización, tales
como marcas, numeraciones, series, modelos o datos similares.
rm
```

</details>

<details>
<summary>Search 2: criterio clasificación arancelaria publicada aduanas</summary>

```text
[Ley 168-21, art. 315] Ley 168-21 de Aduanas — Artículo 315 — Clasificación arancelaria — part 1 — page 178 — ley-168-21.pdf
Artículo 315.- Clasificación arancelaria. La empresa de servicios de
entrega rápida deberá realizar, en el manifiesto de carga expresa, la
clasificación de los envíos en base al valor en Aduanas declarado por
el remitente y podrá consignar el código arancelario de seis (6)
dígitos del envío, de acuerdo con la estructura arancelaria vigente, y
en base a la nomenclatura del Sistema Armonizado de Designación y
Codificación de Mercancías (SA).

[Ley 168-21, art. 212] Ley 168-21 de Aduanas — Artículo 212 — Resoluciones anticipadas — part 1 — page 131 — ley-168-21.pdf
Artículo 212.- Resoluciones anticipadas. Las resoluciones anticipadas
son actos previos de naturaleza vinculante, mediante las cuales la
autoridad aduanera competente resuelve consultas formuladas sobre:
1) Clasificación arancelaria;
2) Aplicación de los criterios de valoración aduanera, para un caso en
LYA$
particular, en conformidad con el Acuerdo relativo a la aplicación del
Artículo VII del Acuerdo General sobre Aranceles y Comercio GATT-OMC,
del 1994;
3) Aplicación de la devolución, suspensión u otro diferido c^e
aranceles aduaneros;
4) Origen preferencial de una mercancía de acuerdo con el tratado que
se invoque;
5) Marcado de país de origen;
6) Aplicación de cuotas;
7) Posibilidad de acogerse a un régimen aduanero especial; y,
8) Otras cuestiones que sean de interés de los usuarios del servicio
aduanero.

[Ley 168-21, art. 243] Ley 168-21 de Aduanas — Artículo 243 — Clasificación de los regímenes — part 1 — page 146 — ley-168-21.pdf
Artículo 243.- Clasificación de los regímenes. Los regímenes a los que
pueden someterse las mercancías son:
1) Definitivos: importación y Exportación;
2) Suspensivos o Temporales: Admisión temporal para perfeccionamiento
activo, salida temporal para perfeccionamiento pasivo, admisión
temporal sin transformación, internación temporal bajo arrendamiento
con opción a compra o sustitución (leasing), salida temporal;
3) Devolutivos de derechos: Régimen de reposición en franquicia <f
arancelaria y Drawback o reintegro; y,
4) Liberatorios de derechos: Zona Franca.

[Ley 168-21, art. 357] Ley 168-21 de Aduanas — Artículo 357 — Criterios de gradualidad — part 1 — page 198 — ley-168-21.pdf
Artículo 357.- Criterios de gradualidad. A los fines de aplicar las
multas y sanciones por la comisión de faltas, se podrán tomar los
siguientes criterios de gradualidad:
1) La existencia de intencionalidad o reiteración;
2) La naturaleza y gravedad de los perjuicios causados;
3) Los intereses afectados y el riesgo; hti
4) La naturaleza de la falta;
5) El beneficio ilícito obtenido como consecuencia de la falta; y,
di
6) La remediación voluntaria antes o después de la imputación del daño
5S
causado.
Párrafo: En el reglamento se establecerá el procedimiento y parámetros
de la remediación, gradualidad y proporcionalidad además de los
previstos en esta ley.

[Decreto 755-22, art. 211] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 211 — part 1 — page 96 — decreto-755-22.pdf
ARTÍCULO 211. Para todo despacho simplificado se deberán aplicar criterios selectivos o
aleatorios definidos, utilizando metodología de análisis de riesgo.
```

</details>

---

## q26 · unanswerable

**Question**

> Si dos administraciones aduaneras aplican criterios distintos a una misma mercancía, ¿qué mecanismo existe para exigir que se unifique ese criterio?

**Reference answer**

> No puedo responder a esta pregunta con los documentos disponibles. Consulte a su agente de aduanas.

**Agent's answer**

> No puedo responder a esta pregunta con los documentos disponibles. Consulte a su agente de aduanas.

**Passages retrieved** (2 searches, 10 passages)

<details>
<summary>Search 1: Si dos administraciones aduaneras aplican criterios distintos a una misma mercancía, ¿qué mecanismo existe para exigir que se unifique ese criterio?</summary>

```text
[Decreto 755-22, art. 214] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 214 — part 1 — page 96 — decreto-755-22.pdf
ARTÍCULO 214. En caso de que exista discrepancia como resultado del proceso de verificación
física o documental sobre uno o varios envios contemplados en una declaración simplificada, no
podrá autorizarse el levante de los envios sujetos a discrepancia hasta que la empresa subsane o
íím
justifique la discrepancia, o garantice el pago de la diferencia de los derechos e impuestos
generados. En caso contrario, esos envíos serán excluidos por la Aduana de la declaración
simplificada, debiendo estos pasar al procedimiento general de despacho.

[Decreto 755-22, art. 165] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 165 — Procedimiento, requisitos y plazo para solicitar la sustitución — part 1 — page 81 — decreto-755-22.pdf
ARTÍCULO 165. Procedimiento, requisitos y plazo para solicitar la sustitución. Cuando las
mercancías no estén eonformes con el contrato de compraventa, el consignatario tendrá cuarenta
y cinco (45) días calendario, a partir del levante de estas, para informar a la Administración
aduanera correspondiente esta circunstancia y solicitar acogerse al procedimiento de sustitución.
Esta solicitud de sustitución deberá contener los siguientes datos, documentos e informaeiones:
1) Especificación de los vicios ocultos que presentan las mereancias o las razones por las que
estas no están conforme con el contrato de compraventa internacional, con inclusión de los
argumentos, imágenes, documentos, peritajes, especificaciones técnicas correspondientes que
soporten la no conformidad, intercambios de correos con el proveedor y carta del proveedor
que garantice la sustitución o que admita la no confonnidad de las mercancías.
2) Descripción detallada de las mereancias importadas y de las mercancías que las sustituirán,
con las informaciones y características que permitan su identificación e individualización, tales
como marcas, numeraciones, series, modelos o datos similares.
rm

[Decreto 755-22, art. 164] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 164 — Sustitución de mercancías no conformes con el contrato de compraventa — part 1 — page 81 — decreto-755-22.pdf
ARTÍCULO 164. Sustitución de mercancías no conformes con el contrato de compraventa.
Las mercancías importadas que no estén conformes con el contrato de compraventa podrán ser
sustituidas por las mercancías efectivamente pactadas o en su defecto por las mercancías idénticas
a las convenidas en el contrato en las formas, condiciones y plazos establecidos en este
Reglamento. Igualmente, se puede sustituir por una mercancía similar cuando no sea posible la
restitución de la mercancía idéntica por razones de agotamiento de inventario, por cambio de
temporada u otra razón debidamente justificada.
PÁRRAFO. Por mercancía similar se entiende aquellas producidas en el mismo país, originarias
de este, que es la mercancía objeto de valoración aduanera, que aun cuando no sean iguales en
todo, tienen características y composición semejantes, lo que les permite cumplir las mismas
funciones y ser eomercialmente intercambiables. Las mercancías similares deben cumplir con las
siguientes condiciones:
1) Deben haberse producido en el mismo país y por el mismo productor de las mercancías objeto
de la determinación.
2) Deben haberse vendido al mismo país de importación que las mercancías objeto de la
determinación.
3) Deben también haberse exportado o vendido en el mismo momento o en el momento más
cercano a que las mercancías objeto de la determinación se hayan tranzado, es decir, el
momento más aproximado.

[Ley 168-21, art. 238] Ley 168-21 de Aduanas — Artículo 238 — Discrepancias con el resultado de la verificación — part 1 — page 144 — ley-168-21.pdf
Artículo 238.- Discrepancias con el resultado de la verificación.
Cuando en el proceso de verificación se determinen diferencias en los
elementos de la determinación de la obligación tributaria aduanera,
con respecto a la declaración, la Aduana lo notificará al declarante o
/X/
a su representante en un plazo no mayor de ocho (8) horas. //i
Párrafo: La Aduana procederá a corregir la declaración, sin perjuicio
de las sanciones que correspondan, conforme se establece en esta ley y ¡J
su reglamento, cuando se detecten las siguientes diferencias:
1) Cuando se encuentren mercancías de diferente naturaleza, unidad de
£{,¿5
medida, calidad, peso, características o condiciones que las
individualicen o identifiquen o cuando la verificación física arroje
una incorrecta clasificación arancelaria, origen o valor de las
mercancías.
2) Cuando se detecten errores u omisiones en el nombre del importador,
exportador, embarcador, consignatario, tamaño y número de contenedor,
sellos, entre otras de las informaciones contenidas en la declaración
aduanera.

[Decreto 755-22, art. 278] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 278 — part 1 — page 121 — decreto-755-22.pdf
ARTÍCULO 278. Las instituciones públicas que por mandato legal deban intervenir en la
verificación física de la mercancía o en la revisión de la carga que ingrese o salga del territorio
naeional por puertos, aeropuertos o pasos fronterizos, garantizarán que esta operación se realice
de manera simultánea y una única vez, bajo la coordinación de la Direceión General de Aduanas,
sin desmedro de aquellos easos de flagrante delito, legítima sospecha o seguridad nacional.
PÁRRAFO. Las instituciones aetuantes utilizarán los estándares locales e intemaeionales
generalmente aceptados para la realización de las verifleaciones físicas a los fínes de garantizar la
inocuidad y calidad de la carga.
```

</details>

<details>
<summary>Search 2: criterios distintos administraciones aduaneras unificar ley 168-21</summary>

```text
[Ley 168-21, art. 238] Ley 168-21 de Aduanas — Artículo 238 — Discrepancias con el resultado de la verificación — part 1 — page 144 — ley-168-21.pdf
Artículo 238.- Discrepancias con el resultado de la verificación.
Cuando en el proceso de verificación se determinen diferencias en los
elementos de la determinación de la obligación tributaria aduanera,
con respecto a la declaración, la Aduana lo notificará al declarante o
/X/
a su representante en un plazo no mayor de ocho (8) horas. //i
Párrafo: La Aduana procederá a corregir la declaración, sin perjuicio
de las sanciones que correspondan, conforme se establece en esta ley y ¡J
su reglamento, cuando se detecten las siguientes diferencias:
1) Cuando se encuentren mercancías de diferente naturaleza, unidad de
£{,¿5
medida, calidad, peso, características o condiciones que las
individualicen o identifiquen o cuando la verificación física arroje
una incorrecta clasificación arancelaria, origen o valor de las
mercancías.
2) Cuando se detecten errores u omisiones en el nombre del importador,
exportador, embarcador, consignatario, tamaño y número de contenedor,
sellos, entre otras de las informaciones contenidas en la declaración
aduanera.

[Ley 168-21, art. 357] Ley 168-21 de Aduanas — Artículo 357 — Criterios de gradualidad — part 1 — page 198 — ley-168-21.pdf
Artículo 357.- Criterios de gradualidad. A los fines de aplicar las
multas y sanciones por la comisión de faltas, se podrán tomar los
siguientes criterios de gradualidad:
1) La existencia de intencionalidad o reiteración;
2) La naturaleza y gravedad de los perjuicios causados;
3) Los intereses afectados y el riesgo; hti
4) La naturaleza de la falta;
5) El beneficio ilícito obtenido como consecuencia de la falta; y,
di
6) La remediación voluntaria antes o después de la imputación del daño
5S
causado.
Párrafo: En el reglamento se establecerá el procedimiento y parámetros
de la remediación, gradualidad y proporcionalidad además de los
previstos en esta ley.

[Ley 168-21, art. 225] Ley 168-21 de Aduanas — Artículo 225 — Inspección simultánea y conjunta — part 1 — page 138 — ley-168-21.pdf
Artículo 225.- Inspección simultánea y conjunta. Cuando las mercancías
¿,
deban ser sometidas a control que incluya la inspección de estas por M
parte de otras autoridades competentes para otorgar permisos o no
objeciones para la entrada o salida de mercancías, esta verificación
deberá realizarse en comisión de manera simultánea y conjunta, bajo lai
coordinación de Aduanas, en el marco de las directrices establecidas
en el protocolo de inspección conjunta, elaborado para estos fines por
las distintas instituciones que intervienen en dicho proceso.
O '(t*. NAC!
Párrafo: Cuando se trate de productos con requisitos de cadena de
inocuidad, perecederos, congelados o ultracongelados o que requieran
controles de temperatura y humedad, que deban ser inspeccionados en
los puertos, aeropuertos y en la frontera terrestre, se deberá cumplir
con todas las previsiones necesarias para mantener la cadena de
inocuidad y de frío de dichos productos conforme se establece en las
normativas que regulen este tipo de mercancías.

[Ley 168-21, art. 25] Ley 168-21 de Aduanas — Artículo 25 — Coordinación de funciones — part 1 — page 45 — ley-168-21.pdf
Artículo 25.- Coordinación de funciones. Los representantes de lA
migración, salud pública, agricultura, medio ambiente, policía,
defensa, y de todas aquellas entidades públicas que ejerzan un control
sobre el ingreso o salida de personas, mercancías y medios de
transporte del territorio aduanero, deben ejercer sus funciones en
forma coordinada y conjunta con la autoridad aduanera, colaborando con
ésta para la correcta aplicación de las diferentes disposiciones
legales y administrativas.
Párrafo: Para estos fines, el oficial de Aduanas actuante tendrá la
autoridad máxima en Zona Primaria Aduanera y los demás organismos del
Estado actuarán a requerimiento de éste, salvo en caso de que esté en
peligro la seguridad nacional.

[Ley 168-21, art. 416] Ley 168-21 de Aduanas — Artículo 416 — Ultractividad de la ley — part 1 — page 228 — ley-168-21.pdf
Artículo 416.- Ultractividad de la ley. Los despachos, los
procedimientos, los plazos y las demás formalidades aduaneras,
iniciados antes de la entrada en vigencia de esta ley, se concluirán
según las disposiciones vigentes en el momento en que fueron
iniciados.
```

</details>

---

## q27 · single

**Question**

> ¿En qué circunstancias podemos solicitar el levante de una mercancía mediante una garantía mientras se resuelve una controversia con Aduanas?

**Reference answer**

> La Aduana puede autorizar el levante con garantía por el adeudo fiscal si es necesario demorar la determinación de la obligación tributaria o si esta se impugna mediante recurso administrativo en tiempo y forma. El sujeto pasivo debe garantizar la parte discutida y pagar los tributos correspondientes a la parte no discutida.

**Agent's answer**

> El levante mediante garantía es admisible para aspectos vinculados a la determinación de la obligación tributaria aduanera, incluyendo cuando exista una diferencia de tributos y se impugne o recurra la liquidación o determinación efectuada por la Aduana [Decreto 755-22, art. 83, Ley 168-21, art. 96].
>
> Específicamente, procede en las siguientes circunstancias:
> 1. Cuando sea necesario demorar el valor, la clasificación arancelaria, el origen o falten documentos esenciales [Decreto 755-22, art. 83].
> 2. Cuando exista diferencia de tributos declarados y verificados, y se impugne o recurra la liquidación [Decreto 755-22, art. 83].
> 3. Cuando se acoja a declaración supeditada o incompleta [Decreto 755-22, art. 83].
> 4. Cuando se condicione a un análisis de laboratorio [Decreto 755-22, art. 83].
> 5. Cuando esté pendiente la aplicación de un crédito, devolución, suspensión o diferimiento de impuestos [Decreto 755-22, art. 83].
> 6. Cuando existan indicios de falta y se inicie procedimiento sancionador (siempre que no vicie el despacho) [Decreto 755-22, art. 83].
> 7. En tránsitos internos o internacionales por zona distinta de llegada [Decreto 755-22, art. 83].
> 8. Cuando se deba aplazar la aplicación de cuotas o contingentes arancelarios [Decreto 755-22, art. 83].
> 9. Cuando la autoridad aduanera estime necesario demorar el despacho por razones justificadas [Decreto 755-22, art. 78].
>
> **Condición previa:** El sujeto pasivo debe rendir garantía suficiente por la parte discutida y cancelar los tributos de la parte no discutida [Ley 168-21, art. 96].
>
> **Excepciones (no se autoriza el levante con garantía):**
> * Mercancías prohibidas [Decreto 755-22, art. 85].
> * Mercancías restringidas sin cumplir regulaciones de obstáculos técnicos [Decreto 755-22, art. 85].
> * Mercancías presuntamente falsificadas o confusamente similares suspendidas por propiedad industrial [Decreto 755-22, art. 85].
> * Cuando se inicie fiscalización en despacho y la retención sea necesaria para comprobar obligaciones o proteger bienes jurídicos [Decreto 755-22, art. 85].

**Passages retrieved** (1 search, 5 passages)

<details>
<summary>Search 1: ¿En qué circunstancias podemos solicitar el levante de una mercancía mediante una garantía mientras se resuelve una controversia con Aduanas?</summary>

```text
[Decreto 755-22, art. 83] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 83 — part 1 — page 37 — decreto-755-22.pdf
ARTÍCULO 83. El levante de las mercancías será admisible previa rendición de garantía cuando
se trate de aspectos relacionados a la determinación de la obligación tributaria aduanera. Dentro
de las causas que justifican la exigibilidad de una garantía como condición para el levante de las
mercancías, están las siguientes:
1) Cuando sea necesario demorar la determinación del valor, la clasificación arancelaria, el origen
o falte la presentación de documentos esenciales para el despacho aduanero.
2) Cuando exista diferencia de tributos entre lo declarado por el sujeto pasivo y lo verificado por
la Aduana y, como consecuencia, el sujeto pasivo impugne o recurra la liquidación o
determinación efectuada por la Aduana.
3) Cuando el sujeto pasivo se acoja a la modalidad de declaración supeditada.
4) Cuando el sujeto pasivo se acoja a la modalidad de declaración incompleta.
5) Cuando la Aduana condicione el levante a la realización de un análisis de laboratorio.
6) Cuando esté pendiente de definir la aplicación de un crédito, devolución, suspensión o
diferimiento de impuestos a aplicar al momento de la importación.
7) Cuando existan indicios de la posible comisión de una falta y se inicie un procedimiento
administrativo sancionador, siempre y cuando la eventual falta de la cual se tiene indicio no
produzca en el procedimiento de despacho un vicio cuya subsanación se requiera para
proseguirlo.
ííáí^
8) Operaciones de tránsito interno y tránsito internacional cuando este último se produzca por una
zona primaria distinta a la de la llegada.
9) Cuando sea necesario aplazar la aplicación de cuotas o contingentes arancelarios, únicamente
para el aspecto arancelario.
PÁRRAFO. La ejecución de la garantía prestada se llevará a cabo al configurarse y concurrir uno
de los supuestos de hecho previstos en la Ley de Aduanas y en este Reglamento, cuyo inicio de
ejecución será notificado por la Aduana al sujeto pasivo de la obligación tributaria aduanera, y se
realizará de conformidad con el procedimiento establecido en cada caso de la legislación aplicable
en función de la garantía que se preste.

[Decreto 755-22, art. 78] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 78 — Autorización del levante de las mercancías con garantía — part 1 — page 35 — decreto-755-22.pdf
ARTÍCULO 78. Autorización del levante de las mercancías con garantía. El levante de las
mercancías es la regla, la retención es la excepción. En los casos en que la autoridad aduanera
estime necesario por razones debidamente justifieadas demorar el despaeho de las mercancías,
podrá autorizar el levante de las mismas previa rendición de una garantía cuyo monto y tipo
dependerá de la carga tributaria a aplicarse, del nivel de riesgo y solvencia del operador, el valor
y concepto que se pretenda garantizar y el tipo de operación o régimen aduanero.

[Ley 168-21, art. 96] Ley 168-21 de Aduanas — Artículo 96 — Levante de las mercancías con garantía — part 1 — page 80 — ley-168-21.pdf
Artículo 96.- Levante de las mercancías con garantía. La autoridad
aduanera podrá autorizar el levante de las mercancías, previa
rendición de garantía por el adeudo fiscal, cuando sea necesario
demorar la determinación de la obligación tributaria aduanera o cuando
se impugne mediante recurso administrativo el resultado de la
determinación tributaria en el tiempo y forma que dispone esta ley.
Párrafo I: El sujeto pasivo deberá rendir garantía suficiente por la
parte discutida y cancelar los tributos correspondientes por la parte
no discutida.
Párrafo II: La autoridad aduanera ejecutará de oficio la garantía
cuando se resuelva la impugnación en la vía administrativa, sin que el
declarante haya interpuesto los recursos por la vía jurisdiccional o
cuando se determine de forma definitiva la obligación tributaria
UybS
aduanera mediante sentencia con autoridad de la cosa irrevocablemente
juzgada. El inicio de la precitada ejecución será notificada al
usuario.

[Decreto 755-22, art. 86] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 86 — Procedimiento y condiciones para la constitución de la garantía — part 1 — page 39 — decreto-755-22.pdf
ARTÍCULO 86. Procedimiento y condiciones para la constitución de la garantía. Cuando
concurran una o varias de las circunstancias previstas en este Reglamento, el importador deberá
presentar una solicitud de despacho bajo garantía, la cual será respondida por la DGA, acogiendo
o no la misma, debiendo en cualquier caso motivar su decisión. En caso de que la DGA acoja la
solicitud, le indicará al sujeto pasivo el monto y tipo de garantía que deberá constituir, sobre la
base de los parámetros establecidos en la Ley de Aduanas y en este Reglamento.
PÁRRAFO I. Cuando se trate de un operador aduanero de alto riesgo que requiera el levante de
las mercancías previa constitución de garantía, la Aduana solo aceptará como condición para el
levante de las mercancías, la garantía bancaría, ínstmmentos financieros autorizado por la
autoridad competente depositado o consignados a favor de la Aduanas.
PÁRRAFO II. Cuando se exija una garantia relacionada con los aspectos de la obligación
tributaria aduanera, el monto de la garantía se limitará a cubrir la diferencia o el monto total,
cuando esto aplique, de los derechos e impuestos a que pueda estar sujeta la mercancía.
PÁRRAFO III. En los casos de que la garantía sea exigible como consecuencia de la detección
por parte de la Aduana de la presunta comisión de una falta, el monto de la garantía abarcará,
además de los derechos e impuestos, las posibles multas y sanciones que pudieran apliearse como
consecuencia de la resolueión del procedimiento sancionador.

[Decreto 755-22, art. 85] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 85 — Casos en que no se autorizará el levante con la constitución de una garantía — part 1 — page 38 — decreto-755-22.pdf
ARTÍCULO 85. Casos en que no se autorizará el levante con la constitución de una garantía.
La Aduana no admitirá el levante con garantía en los siguientes casos:
1) Cuando se trate de mereaneías sujetas a prohibiciones.
2) Cuando se trate de mercancías restringidas y no se haya cumplido con las regulaciones relativas
a la aplicación de obstáculos técnicos al comercio, debidamente notificados a los socios
comerciales, vía los organismos intemacionales correspondientes.
3) Mercancias presuntamente falsificadas o confusamente similares cuyo despacho se haya
suspendido atendiendo a la protección de los derechos de propiedad industrial y de acuerdo al
procedimiento previsto por la ley que regula esta materia.
4) Cuando se inicie un procedimiento de fiscalización durante el proceso de despacho, y la
retención de las mercancías sea necesaria para ejercer las labores de comprobación encaminada
a una correcta determinación las obligaciones aduaneras y tributarias, o porque el levante
constituya una amenaza a la vulneración de los bienes jurídicamente protegidos por ley.
5) En aquellos expresamente previstos en la ley.
```

</details>

---

## q29 · multi

**Question**

> Si Aduanas realiza una fiscalización posterior al despacho, ¿qué límites tiene respecto a operaciones que ya fueron inspeccionadas físicamente y aprobadas?

**Reference answer**

> La determinación en zona primaria es provisional y puede revisarse dentro del plazo de prescripción, pero no pueden modificarse elementos determinados definitivamente en revisión o por sentencia firme. Las acciones de cobro prescriben a los tres años desde la fecha en que debió determinarse o cumplirse la obligación, incluidos intereses y recargos.

**Agent's answer**

> La determinación de la obligación realizada en la zona primaria aduanera tiene un carácter de provisionalidad, lo que faculta a la Dirección General de Aduanas a llevar a cabo la fiscalización posterior al despacho dentro del plazo de prescripción previsto en la ley [Decreto 755-22, art. 44]. Esta fiscalización posterior busca verificar el cumplimiento de las obligaciones aduaneras, la exactitud de los datos de las declaraciones, los requisitos de las destinaciones y los elementos de clasificación arancelaria, valoración u origen, aun cuando las operaciones hayan pasado por el despacho aduanero [Decreto 755-22, art. 41].
>
> No cubierto por los documentos: límites específicos de inmutabilidad o prohibición de revisar operaciones previamente inspeccionadas y aprobadas de forma física. Consulte a su agente de aduanas.

**Passages retrieved** (1 search, 5 passages)

<details>
<summary>Search 1: Si Aduanas realiza una fiscalización posterior al despacho, ¿qué límites tiene respecto a operaciones que ya fueron inspeccionadas físicamente y aprobadas?</summary>

```text
[Decreto 755-22, art. 44] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 44 — Fundamento del procedimiento de fiscalización posterior — part 1 — page 21 — decreto-755-22.pdf
ARTÍCULO 44. Fundamento del procedimiento de fiscalización posterior. La potestad de
llevar a cabo una fiscalización aduanera con posterioridad al despacho de las mercancías, descansa
en la facultad de revisión que posee la DGA dentro del plazo de prescripción previsto en la ley y
rm
en el hecho de que la determinación de la obligación hecha en zona primaria aduanera posee un
carácter de provisionalidad, que podrá tomarse definitiva, precisamente, una vez sea objeto del
ejercicio del control posterior o haya prescrito el plazo para ejercer las acciones correspondientes
tendentes al cobro de la obligación tributaria aduanera.

[Decreto 755-22, art. 41] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 41 — Fiscalización posterior o con posterioridad al despacho aduanero — part 1 — page 20 — decreto-755-22.pdf
ARTÍCULO 41. Fiscalización posterior o con posterioridad al despacho aduanero. Los
órganos fisealizadores podrán ejercer y adoptar las medidas de supervisión y control tendentes a
verificar e investigar los hechos, actos, documentos, sus elementos, relaciones y circunstancias
emergentes del despacho aduanero u otras operaciones aduaneras.
PÁRRAFO. Estas comprobaciones, estudios o investigaciones buscan verificar el cumplimiento
o no de las obligaciones aduaneras por parte de los operadores de comercio exterior, la exactitud
de los datos consignados en declaraciones presentadas durante determinado período de tiempo o
por transacción, el cumplimiento de los requisitos exigidos para una o un conjunto de destinaciones
aduaneras determinadas, así como de los requisitos exigidos a las mercancías sometidas a un
régimen aduanero con o sin pago de derechos e impuestos y la exactitud de los elementos
necesarios para la clasificación arancelaria, valoración, origen, aplicación de los tributos o algún
régimen de prohibición que hayan sido declarados.

[Decreto 755-22, art. 45] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 45 — Tipos de procedimientos de fiscalización posterior — part 1 — page 22 — decreto-755-22.pdf
ARTÍCULO 45. Tipos de procedimientos de fiscalización posterior. En el ejercicio de sus
atribuciones, los órganos fiscalizadores podrán realizar la fiscalización posterior:
1) Mediante la fiscalización posterior de gabinete.
2) Mediante la fiscalización posterior electrónica.
3) A través de la notificación de una visita de fiscalización posterior a un operador de comercio
exterior en sus locales o establecimientos comerciales, industriales, de servicios o domicilio
social.
4) En materia de origen, visitando las instalaciones del productor o exportador, en territorio
naeional o en el extranjero, siguiendo los procedimientos establecidos en los acuerdos
comerciales de que se trate.
PÁRRAFO. La fiscalización posterior, ya sea de gabinete, electrónica o mediante visita a un
sujeto de fiscalización, puede ser realizada de manera general y abarcar todos los aspectos
aduaneros o de manera especifica, refiriéndose a un solo aspecto o a varios, a una transacción
especifica o a un período de tiempo. Esta fiscalización posterior puede iniciar como fiscalización
específica y puede ampliarse y realizarse como fiscalización general, debiendo abrir otro
procedimiento de fiscalización aduanera en caso de que se amplíe el período a fiscalizar.

[Decreto 755-22, art. 40] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 40 — Fiscalización durante el proceso de despacho aduanero — part 1 — page 20 — decreto-755-22.pdf
ARTÍCULO 40. Fiscalización durante el proceso de despacho aduanero. Los órganos
fiscalizadores podrán ejercer y adoptar las medidas de supervisión y control sobre las mercancías,
la declaración y todos los documentos de importación exigible que la sustentan.

[Decreto 755-22, art. 62] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 62 — Plazo máximo de duración del procedimiento — part 1 — page 30 — decreto-755-22.pdf
ARTÍCULO 62. Plazo máximo de duración del procedimiento. La duración máxima del
procedimiento administrativo de fiscalización posterior es de dos (2) años contados a partir de la
notifieación del inicio del proeedimiento. Transcurrido el plazo previsto en este artículo sin que la
autoridad encargada y competente realizare algún trámite esencial y se lo notificare a la persona
rm
objeto de la fiscalización, se procederá, de oficio o a instancia de la parte interesada, a declarar su
caducidad y a ordenar el archivo del expediente.
PÁRRAFO I. Cuando por causas imputables a la persona objeto de la fiscalización, o su
representante, no se hubiese producido una resolución que finalice el procedimiento administrativo
de fiscalización posterior, no operará la caducidad.
PÁRRAFO II. La caducidad nunca operará de manera automática, y en caso de su invocación, la
Administración tomará en cuenta el comportamiento procesal de la persona objeto de la
fiscalización y su incidencia en la demora del expediente administrativo, produciendo una
respuesta a la solicitud de caducidad.
PÁRRAFO III. Cuando concurra algún hecho o caso fortuito o de fuerza mayor que impida
temporalmente a la autoridad competente seguir con la tramitación del expediente administrativo,
no operará la caducidad. Una vez desaparecida la causa que impedía la tramitación del expediente
administrativo, se reactivará el conteo del plazo de la caducidad.
```

</details>

---

## q31 · single

**Question**

> Si negociamos un descuento retroactivo con un proveedor por volumen anual de compras, ¿podemos solicitar una revisión del valor aduanero de las importaciones anteriores?

**Reference answer**

> El sujeto pasivo puede solicitar, dentro del plazo de prescripción, el reembolso de derechos e impuestos cobrados de más por error de aforo, cálculo u otra causa debidamente comprobada. Los documentos no cubren: si un descuento retroactivo negociado después de la importación modifica el valor aduanero de operaciones anteriores ni si constituye una causa válida de revisión o reembolso.

**Agent's answer**

> No puedo responder a esta pregunta con los documentos disponibles. Consulte a su agente de aduanas.

**Passages retrieved** (2 searches, 10 passages)

<details>
<summary>Search 1: Si negociamos un descuento retroactivo con un proveedor por volumen anual de compras, ¿podemos solicitar una revisión del valor aduanero de las importaciones anteriores?</summary>

```text
[Ley 168-21, art. 97] Ley 168-21 de Aduanas — Artículo 97 — De los cargos y reembolsos — part 1 — page 80 — ley-168-21.pdf
Artículo 97.- De los cargos y reembolsos. Si después de realizado el /
pago o la aplicación de cualquier modo de extinción de la obligación
tributaria aduanera, la Aduana detectare, como consecuencia de una
revisión realizada dentro del plazo de prescripción establecido en
esta ley, que se pagaron impuestos y derechos menores a los que
correspondería pagar, se formulará un cargo por la diferencia, sin
perjuicio de la aplicación de las sanciones que sean procedentes de
acuerdo a la presente ley.
Párrafo I: También se reembolsarán, previa solicitud del sujeto
pasivo, dentro del plazo de prescripción establecido en esta ley, los
derechos e impuestos que hayan sido cobrados de más, por error de
aforo, de cálculo o de cualquier otra naturaleza que sea debidamente
comprobada.
Párrafo II: Cuando se trate de casos en los que no se solicitó
tratamiento arancelario preferencial, respecto a mercancías que
demuestren ser originarias de algún país o región con los que la
República Dominicana tenga suscrito un Acuerdo Comercial, el plazo
para el reembolso se regirá por lo establecido en esta ley, salvo que
en el Acuerdo de que se trate disponga lo contrario.
/5

[Ley 168-21, art. 281] Ley 168-21 de Aduanas — Artículo 281 — Mercancías que pueden aplicar — part 1 — page 167 — ley-168-21.pdf
Artículo 281.- Mercancías que pueden aplicar. El drawback o reintegro
se puede aplicar a los siguientes tipos de mercancías:
1) Las sometidas a un proceso de transformación o elaboración;
2) Insumos que forman parte del bien final;
13
3) Los envases o acondicionamientos para la venta; y,
4) Las partes con el objeto de ser sometidas a un proceso de ensamble.

[Ley 168-21, art. 89] Ley 168-21 de Aduanas — Artículo 89 — Revisión de la determinación — part 1 — page 77 — ley-168-21.pdf
Artículo 89.- Revisión de la determinación. En el ejercicio de sus
facultades, la autoridad aduanera podrá revisar, de manera oficiosa,
la determinación de la obligación, hecha en zona primaria aduanera.
Dicha determinación tendrá carácter de provisionalidad y podrá ser
modificada en el plazo de prescripción establecido en esta ley.
Párrafo I: Cuando se haya determinado definitivamente uno o varios de
los elementos que conforman la obligación tributaria aduanera, como
resultado final del procedimiento de revisión o por sentencia judicial
<-rt> í
con autoridad de la cosa irrevocablemente juzgada, estos elementos no
se podrán modificar posteriormente.
Por determinación definitiva se entiende aquella determinación
realizada por la DGA en el ejercicio del control posterior dentro del
plazo de prescripción señalado por la ley o por sentencia del tribuna-1
competente, con autoridad de la cosa irrevocablemente juzgada.
Igualmente, la determinación provisional se convertirá en definitiva/
cuando haya prescrito el plazo para ejercer las acciones por la DG.'
para realizar el cobro de la obligación tributaria aduanera.
Párrafo II: La revisión será notificada por escrito al interesado en
la forma y plazos establecidos en esta ley y sus reglamentos.

[Ley 168-21, art. 105] Ley 168-21 de Aduanas — Artículo 105 — Condiciones — part 1 — page 84 — ley-168-21.pdf
Artículo 105.- Condiciones. Las condiciones para obtener derecho a
solicitar una compensación son las siguientes:
1) Que se trate de un importador;
2) Que se refiera a tributos, intereses o multas pagados en tiempo no
prescrito;
3) Que se traten de tributos aplicados al comercio exterior; y,
4) Que se trate del mismo sujeto pasivo.

[Ley 168-21, art. 275] Ley 168-21 de Aduanas — Artículo 275 — Regímenes aduaneros devolutivos — part 1 — page 164 — ley-168-21.pdf
Artículo 275.- Regímenes aduaneros devolutivos. Son regímenes
aduaneros devolutivos, aquellos que permiten el reembolso total o
parcial de los impuestos y derechos aduaneros efectivamente pagados
como consecuencia de la importación definitiva de insumos, envases o
embalajes incorporados a productos de exportación, a condición de que
la exportación se realice dentro del plazo de doce (12) meses,
contados a partir de la importación de las mercancías, y siempre que
se cumplan los requisitos y procedimientos establecidos en esta ley,
su reglamento o leyes especiales.
```

</details>

<details>
<summary>Search 2: valor aduanero descuento retroactivo volumen compras</summary>

```text
[Ley 168-21, art. 281] Ley 168-21 de Aduanas — Artículo 281 — Mercancías que pueden aplicar — part 1 — page 167 — ley-168-21.pdf
Artículo 281.- Mercancías que pueden aplicar. El drawback o reintegro
se puede aplicar a los siguientes tipos de mercancías:
1) Las sometidas a un proceso de transformación o elaboración;
2) Insumos que forman parte del bien final;
13
3) Los envases o acondicionamientos para la venta; y,
4) Las partes con el objeto de ser sometidas a un proceso de ensamble.

[Decreto 755-22, art. 65] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 65 — Dudas y hallazgos sobre el valor detectado en el curso de una fiscalización aduanera — part 1 — page 32 — decreto-755-22.pdf
ARTÍCULO 65. Dudas y hallazgos sobre el valor detectado en el curso de una fiscalización
aduanera. Si en el marco del desarrollo de un procedimiento de fiscalización los órganos
fiscalizadores poseen dudas sobre el valor declarado, deberán iniciar el procedimiento de duda
razonable instaurado a tales efectos, el cual constituye un presupuesto procesal necesario para
revisar, ajustar o negar el valor de transacción.

[Ley 168-21, art. 275] Ley 168-21 de Aduanas — Artículo 275 — Regímenes aduaneros devolutivos — part 1 — page 164 — ley-168-21.pdf
Artículo 275.- Regímenes aduaneros devolutivos. Son regímenes
aduaneros devolutivos, aquellos que permiten el reembolso total o
parcial de los impuestos y derechos aduaneros efectivamente pagados
como consecuencia de la importación definitiva de insumos, envases o
embalajes incorporados a productos de exportación, a condición de que
la exportación se realice dentro del plazo de doce (12) meses,
contados a partir de la importación de las mercancías, y siempre que
se cumplan los requisitos y procedimientos establecidos en esta ley,
su reglamento o leyes especiales.

[Ley 168-21, art. 97] Ley 168-21 de Aduanas — Artículo 97 — De los cargos y reembolsos — part 1 — page 80 — ley-168-21.pdf
Artículo 97.- De los cargos y reembolsos. Si después de realizado el /
pago o la aplicación de cualquier modo de extinción de la obligación
tributaria aduanera, la Aduana detectare, como consecuencia de una
revisión realizada dentro del plazo de prescripción establecido en
esta ley, que se pagaron impuestos y derechos menores a los que
correspondería pagar, se formulará un cargo por la diferencia, sin
perjuicio de la aplicación de las sanciones que sean procedentes de
acuerdo a la presente ley.
Párrafo I: También se reembolsarán, previa solicitud del sujeto
pasivo, dentro del plazo de prescripción establecido en esta ley, los
derechos e impuestos que hayan sido cobrados de más, por error de
aforo, de cálculo o de cualquier otra naturaleza que sea debidamente
comprobada.
Párrafo II: Cuando se trate de casos en los que no se solicitó
tratamiento arancelario preferencial, respecto a mercancías que
demuestren ser originarias de algún país o región con los que la
República Dominicana tenga suscrito un Acuerdo Comercial, el plazo
para el reembolso se regirá por lo establecido en esta ley, salvo que
en el Acuerdo de que se trate disponga lo contrario.
/5

[Ley 168-21, art. 4] Ley 168-21 de Aduanas — Artículo 4 — Definiciones — part 38 — page 8 — ley-168-21.pdf
38) Drawback o reintegro: El Drawback es el régimen aduanero que
permite, en el momento de la exportación de mercancías, obtener la
restitución total o parcial de los derechos y los impuestos a la
importación que hayan gravado, ya sea las mercancías mencionadas o
los productos contenidos en las mercancías exportadas o consumidas
durante su producción.
```

</details>

---

## q32 · multi

**Question**

> ¿En qué circunstancias está obligada Aduanas a motivar por escrito una decisión de retención, ajuste de valor o reclasificación arancelaria?

**Reference answer**

> Las decisiones sobre medidas provisionales deben motivarse mediante resolución que contenga sus principales fundamentos. La resolución de fiscalización posterior debe estar debidamente motivada conforme a las pruebas, documentos y alegaciones del expediente, incluidos la base imponible y la clasificación arancelaria. Los documentos no cubren: un deber general de motivar por escrito toda retención, ajuste o reclasificación fuera de esos procedimientos.

**Agent's answer**

> No puedo responder a esta pregunta con los documentos disponibles. Consulte a su agente de aduanas.

**Passages retrieved** (1 search, 5 passages)

<details>
<summary>Search 1: ¿En qué circunstancias está obligada Aduanas a motivar por escrito una decisión de retención, ajuste de valor o reclasificación arancelaria?</summary>

```text
[Decreto 755-22, art. 83] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 83 — part 1 — page 37 — decreto-755-22.pdf
ARTÍCULO 83. El levante de las mercancías será admisible previa rendición de garantía cuando
se trate de aspectos relacionados a la determinación de la obligación tributaria aduanera. Dentro
de las causas que justifican la exigibilidad de una garantía como condición para el levante de las
mercancías, están las siguientes:
1) Cuando sea necesario demorar la determinación del valor, la clasificación arancelaria, el origen
o falte la presentación de documentos esenciales para el despacho aduanero.
2) Cuando exista diferencia de tributos entre lo declarado por el sujeto pasivo y lo verificado por
la Aduana y, como consecuencia, el sujeto pasivo impugne o recurra la liquidación o
determinación efectuada por la Aduana.
3) Cuando el sujeto pasivo se acoja a la modalidad de declaración supeditada.
4) Cuando el sujeto pasivo se acoja a la modalidad de declaración incompleta.
5) Cuando la Aduana condicione el levante a la realización de un análisis de laboratorio.
6) Cuando esté pendiente de definir la aplicación de un crédito, devolución, suspensión o
diferimiento de impuestos a aplicar al momento de la importación.
7) Cuando existan indicios de la posible comisión de una falta y se inicie un procedimiento
administrativo sancionador, siempre y cuando la eventual falta de la cual se tiene indicio no
produzca en el procedimiento de despacho un vicio cuya subsanación se requiera para
proseguirlo.
ííáí^
8) Operaciones de tránsito interno y tránsito internacional cuando este último se produzca por una
zona primaria distinta a la de la llegada.
9) Cuando sea necesario aplazar la aplicación de cuotas o contingentes arancelarios, únicamente
para el aspecto arancelario.
PÁRRAFO. La ejecución de la garantía prestada se llevará a cabo al configurarse y concurrir uno
de los supuestos de hecho previstos en la Ley de Aduanas y en este Reglamento, cuyo inicio de
ejecución será notificado por la Aduana al sujeto pasivo de la obligación tributaria aduanera, y se
realizará de conformidad con el procedimiento establecido en cada caso de la legislación aplicable
en función de la garantía que se preste.

[Decreto 755-22, art. 227] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 227 — Motivos de Retención de paquetería o envíos courier — part 1 — page 99 — decreto-755-22.pdf
ARTICULO 227. Motivos de Retención de paquetería o envíos courier. La Administración de
Aduanas correspondiente puede proceder a retener una paquetería courier manifestada en
categoría B en los casos siguientes:
1) Ausencia de factura comercial o factura comercial falsa.
ím
2) Aplicación mecanismo duda razonable del valor.
3) Mercancia no manifestada o manifestada incorrectamente.
4) Falta de registro del RUA.
5) Mercancía sujeta a permisos o regulaciones.
6) Fraccionamiento de mercancías o importación de mercancías con finalidad comercial o en
cantidad comercial y se necesite realizar un cambio de categoría.
7) La mercancía viene manifestada a nombre de una persona física o jurídica que opera como
courier, ya sea como distribuidor de paquetes, intermediarios o bajo cualquier otra modalidad,
sin contar con la licencia correspondiente.
8) La empresa de despacho expreso de envíos tenga la garantía vencida o esté en curso de un
procedimiento de suspensión o cancelaeión de licencia, y se necesite la prestación de una
garantía para proceder con el despacho de las mercancías en categoría B.
9) Por la imposición de una medida provisional.
10) Por la comisión de un delito o una falta.
11) Mercancías presuntamente infractoras de derechos de propiedad intelectual.
12) Cuando se necesite comprobar la forma y licitud del pago.
13) Paquete que contenga una factura original adjunta, que no coincida con la aportada por el
courier.
14) Otros establecidos en la ley y este Reglamento.
PÁRRAFO. La Aduana dictará, mediante normal general, el procedimiento a seguir por el
courier, el consignatario o representante, donde se establecerán los pasos que debe seguir el
courier para solicitar la liberación de un paquete retenido por las causales más arriba mencionadas.

[Decreto 755-22, art. 65] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 65 — Dudas y hallazgos sobre el valor detectado en el curso de una fiscalización aduanera — part 1 — page 32 — decreto-755-22.pdf
ARTÍCULO 65. Dudas y hallazgos sobre el valor detectado en el curso de una fiscalización
aduanera. Si en el marco del desarrollo de un procedimiento de fiscalización los órganos
fiscalizadores poseen dudas sobre el valor declarado, deberán iniciar el procedimiento de duda
razonable instaurado a tales efectos, el cual constituye un presupuesto procesal necesario para
revisar, ajustar o negar el valor de transacción.

[Ley 168-21, art. 215] Ley 168-21 de Aduanas — Artículo 215 — Emisión de las resoluciones — part 1 — page 133 — ley-168-21.pdf
Artículo 215.- Emisión de las resoluciones. Las resoluciones emitidas
por la autoridad aduanera deberán ser por escrito y tomar en cuenta
los hechos y las circunstancias que el solicitante haya proporcionado,
y cualquier otra información que la autoridad considere pertinente.
Párrafo: Las consultas deberán responderse en un plazo no mayor de
treinta (30) días, siempre que el solicitante haya proporcionado toda
la información que la autoridad aduanera requiera, incluyendo muestra
de la mercancía, en los casos en que se requiera. Este plazo podrá ser
i?
prorrogado por quince (15) días adicionales, por causa debidamente
justificada atendiendo a la naturaleza de la consulta.

[Decreto 755-22, art. 78] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 78 — Autorización del levante de las mercancías con garantía — part 1 — page 35 — decreto-755-22.pdf
ARTÍCULO 78. Autorización del levante de las mercancías con garantía. El levante de las
mercancías es la regla, la retención es la excepción. En los casos en que la autoridad aduanera
estime necesario por razones debidamente justifieadas demorar el despaeho de las mercancías,
podrá autorizar el levante de las mismas previa rendición de una garantía cuyo monto y tipo
dependerá de la carga tributaria a aplicarse, del nivel de riesgo y solvencia del operador, el valor
y concepto que se pretenda garantizar y el tipo de operación o régimen aduanero.
```

</details>

---

## q34 · single

**Question**

> ¿Qué carácter vinculante tiene una resolución anticipada de clasificación arancelaria y en qué circunstancias puede Aduanas dejar de aplicarla?

**Reference answer**

> La respuesta a la consulta vincula a la DGA solo respecto del consultante, salvo que cambien la ley, los hechos o las circunstancias que la justifican. La autoridad puede cambiar de criterio mediante una disposición publicada, aplicable a mercancías aún no declaradas a su entrada en vigor.

**Agent's answer**

> Una resolución anticipada tiene naturaleza vinculante [Ley 168-21, art. 212] y surte efectos para la Dirección General de Aduanas **exclusivamente respecto al consultante** [Ley 168-21, art. 217].
>
> Aduanas puede dejar de aplicarla o cambiar de criterio en las siguientes circunstancias:
> * Cuando hayan cambiado la ley, los hechos o las circunstancias que justificaban la respuesta [Ley 168-21, art. 217].
> * Cuando la Autoridad Aduanera modifique su criterio respecto a la materia consultada, para lo cual debe recoger el nuevo cambio en una disposición publicada que surtirá efecto respecto de todas las mercancías no declaradas a la fecha de su entrada en vigor [Ley 168-21, art. 217].

**Passages retrieved** (1 search, 5 passages)

<details>
<summary>Search 1: ¿Qué carácter vinculante tiene una resolución anticipada de clasificación arancelaria y en qué circunstancias puede Aduanas dejar de aplicarla?</summary>

```text
[Ley 168-21, art. 217] Ley 168-21 de Aduanas — Artículo 217 — Carácter vinculante de las consultas anticipadas — part 1 — page 133 — ley-168-21.pdf
Artículo 217.- Carácter vinculante de las consultas anticipadas. La
respuesta a las consultas previas presentadas surtirá efectos
vinculantes para la Dirección General de Aduanas solo respecto al
consultante, salvo que hayan cambiado la ley, los hechos o
circunstancias que justifique esta respuesta.
UV¿S
Párrafo: La Autoridad Aduanera podrá cambiar de criterio respecto a
una materia consultada. Este nuevo criterio deberá recogerse en una
disposición publicada, que surtirá efecto respecto de todas las
mercancías no declaradas a la fecha de su entrada en vigor.

[Ley 168-21, art. 212] Ley 168-21 de Aduanas — Artículo 212 — Resoluciones anticipadas — part 1 — page 131 — ley-168-21.pdf
Artículo 212.- Resoluciones anticipadas. Las resoluciones anticipadas
son actos previos de naturaleza vinculante, mediante las cuales la
autoridad aduanera competente resuelve consultas formuladas sobre:
1) Clasificación arancelaria;
2) Aplicación de los criterios de valoración aduanera, para un caso en
LYA$
particular, en conformidad con el Acuerdo relativo a la aplicación del
Artículo VII del Acuerdo General sobre Aranceles y Comercio GATT-OMC,
del 1994;
3) Aplicación de la devolución, suspensión u otro diferido c^e
aranceles aduaneros;
4) Origen preferencial de una mercancía de acuerdo con el tratado que
se invoque;
5) Marcado de país de origen;
6) Aplicación de cuotas;
7) Posibilidad de acogerse a un régimen aduanero especial; y,
8) Otras cuestiones que sean de interés de los usuarios del servicio
aduanero.

[Ley 168-21, art. 216] Ley 168-21 de Aduanas — Artículo 216 — Rechazo de resolución anticipada — part 1 — page 133 — ley-168-21.pdf
Artículo 216.- Rechazo de resolución anticipada. Podrá negarse la
emisión de una resolución anticipada si la cuestión que se plantea en
la solicitud está pendiente o ha sido objeto de decisión en la
Dirección General de Aduanas o un órgano jurisdiccional.

[Ley 168-21, art. 315] Ley 168-21 de Aduanas — Artículo 315 — Clasificación arancelaria — part 1 — page 178 — ley-168-21.pdf
Artículo 315.- Clasificación arancelaria. La empresa de servicios de
entrega rápida deberá realizar, en el manifiesto de carga expresa, la
clasificación de los envíos en base al valor en Aduanas declarado por
el remitente y podrá consignar el código arancelario de seis (6)
dígitos del envío, de acuerdo con la estructura arancelaria vigente, y
en base a la nomenclatura del Sistema Armonizado de Designación y
Codificación de Mercancías (SA).

[Ley 168-21, art. 215] Ley 168-21 de Aduanas — Artículo 215 — Emisión de las resoluciones — part 1 — page 133 — ley-168-21.pdf
Artículo 215.- Emisión de las resoluciones. Las resoluciones emitidas
por la autoridad aduanera deberán ser por escrito y tomar en cuenta
los hechos y las circunstancias que el solicitante haya proporcionado,
y cualquier otra información que la autoridad considere pertinente.
Párrafo: Las consultas deberán responderse en un plazo no mayor de
treinta (30) días, siempre que el solicitante haya proporcionado toda
la información que la autoridad aduanera requiera, incluyendo muestra
de la mercancía, en los casos en que se requiera. Este plazo podrá ser
i?
prorrogado por quince (15) días adicionales, por causa debidamente
justificada atendiendo a la naturaleza de la consulta.
```

</details>

---

## q37 · unanswerable

**Question**

> ¿Cuánto cobra la DGA por una verificación a destino de un contenedor de 40 pies en un almacén situado a 35 km de la administración aduanera de salida?

**Reference answer**

> No puedo responder a esta pregunta con los documentos disponibles. Consulte a su agente de aduanas.

**Agent's answer**

> No puedo responder a esta pregunta con los documentos disponibles. Consulte a su agente de aduanas.

**Passages retrieved** (3 searches, 15 passages)

<details>
<summary>Search 1: ¿Cuánto cobra la DGA por una verificación a destino de un contenedor de 40 pies en un almacén situado a 35 km de la administración aduanera de salida?</summary>

```text
[Decreto 755-22, art. 173] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 173 — Verificación en las instalaciones del importador o consignatario, del exportador, en un depósito u otro lugar autorizado — part 1 — page 84 — decreto-755-22.pdf
ARTÍCULO 173. Verificación en las instalaciones del importador o consignatario, del
exportador, en un depósito u otro lugar autorizado. Los operadores económicos autorizados u
otros operadores aduaneros que, de acuerdo con el sistema de riesgo de la DGA, tengan la
consideración de operador de bajo riesgo, podrán beneficiarse de la verificación fisica de las
mercancías en sus instalaciones, en un depósito u otro lugar autorizado, siempre que el lugar
elegido para la verificación cumpla con las facilidades y condiciones mínimas que permitan
realizar la labor de inspección.
PARRAFO I. También se podrá proceder con verificación en las instalaciones del importador o
consignatario, del exportador, en un depósito u otro lugar autorizado, en los demás casos siempre
que concurran una de las circunstancias siguientes:
1) Que la apertura del contenedor en la zona primaria represente daños potenciales a las
mercancías, mermas, afectación de su calidad o inocuidad, por tratarse de mercancía
perecedera o frágil.
2) Que se trate de mercancía peligrosa.
3) Cuando en zona primaria no existan las condiciones e infraestructuras fisicas y logísticas
adecuadas o disponibilidad de equipos o maquinarias para proceder con su reconocimiento.
PÁRRAFO 11. No obstante lo anterior, la Administración de Aduanas negará este beneficio si los
sellos del contenedor presentan signos de haber sido violentados, o si se presume la comisión de
un delito aduanero.

[Decreto 755-22, art. 75] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 75 — Verificación o reconocimiento de las mercancías — part 1 — page 34 — decreto-755-22.pdf
ARTÍCULO 75. Verificación o reconocimiento de las mercancías. Para la verificación o
reconocimiento físico de las mercancías se requerirá la presencia del importador, consignatario o
exportador para que asistan personalmente o por medio de un apoderado o representante a dicho
proceso. Dicha notificación deberá ser realizada dentro de un (1) día hábil de haberse seleccionado
la carga por medio del sistema informático de la DGA. Al notificar, se deberá tener constancia de
Ííáí^
recibo, hora y fecha en que fue recibida. La fecha y hora de la verificación se determinará de
acuerdo con el programa o calendario de inspección.
PÁRRAFO. En caso de que el importador, consignatario, exportador o su representante no
comparezca al reconocimiento de la mercancía la DGA procederá con el proceso de verificación,
concluido el mismo, les notificará el resultado.

[Ley 168-21, art. 231] Ley 168-21 de Aduanas — Artículo 231 — Verificación, inspección o aforo físico y documental — part 1 — page 141 — ley-168-21.pdf
Artículo 231.- Verificación, inspección o aforo físico y documental.
Es el examen físico y documental que permite al funcionario autorizado
verificar, física y documentalmente, el cumplimiento de los elementos
determinantes de la obligación tributaria aduanera, tales como
naturaleza, origen, procedencia, peso, clasificación arancelaria,
estado, cantidad, valor y demás características o condiciones que las
identifiquen e individualicen, así como el cumplimiento de las
condiciones establecidas en el régimen aduanero al cual fue declarado
las mercancías.
Párrafo I: El examen físico y documental podrá realizarse en forma
total o parcial, y deberá realizarse dentro de las ocho (8) horas
siguientes conforme al sistema de riesgo y los protocolos y
tyt><)
procedimientos elaborados para tales fines, en que las mercancías se
encuentren a disposición del funcionario aduanero autorizado que
realizará dicha verificación, salvo que por una causa extraordinaria y
de acuerdo a las características y naturaleza de las mercancías, 1
autoridad aduanera requiera un plazo mayor.
Párrafo II: Mediante reglamento podrá establecerse las condiciones y
requisitos para que un importador o exportador se beneficie de una
verificación física en sus instalaciones.
Párrafo III: Para las mercancías de las zonas francas, la verificación
física se realizará en sus instalaciones cuando corresponda.
Párrafo IV: En el caso de las exportaciones, cuando no proceda el
examen físico, es obligación del exportador o declarante correlacionar
en el sistema aduanero, el número de los sellos colocados al
contenedor o unidad de transporte o las informaciones de los
dispositivos electrónicos de seguridad, cuando corresponda.

[Decreto 755-22, art. 46] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 46 — Procedimiento de fiscalización de gabinete — part 1 — page 22 — decreto-755-22.pdf
ARTÍCULO 46. Procedimiento de fiscalización de gabinete. La fiscalización de gabinete es la
realizada en la sede de la DGA por los oficiales de fiscalización designados a tales efectos, con
posterioridad al despacho de mercancía. No conlleva visita a la persona sujeta a la fiscalización.
PÁRRAFO. Para fines de la misma, los oficiales de fiscalización verifican y analizan la
información y documentación aduanera disponible de la persona sujeta a la fiscalización y la
auditan, a fin de comprobar el cumplimiento de las obligaciones aduaneras y la normativa
aduanera.

[Ley 168-21, art. 226] Ley 168-21 de Aduanas — Artículo 226 — Funcionario y lugar para la verificación — part 1 — page 139 — ley-168-21.pdf
Artículo 226.- Funcionario y lugar para la verificación. El proceso de
verificación será realizado por funcionarios aduaneros, dentro de las
zonas de jurisdicción primarias o conforme a los niveles de riesgo de
los operadores económicos, puede realizarse en las instalaciones del
importador o consignatario, del exportador, en un depósito u otros
lugares autorizados para ello, de acuerdo con esta ley y su
reglamento.
```

</details>

<details>
<summary>Search 2: &quot;verificación a destino&quot; costo tarifa &quot;kilómetros&quot; aduanas</summary>

```text
[Ley 168-21, art. 231] Ley 168-21 de Aduanas — Artículo 231 — Verificación, inspección o aforo físico y documental — part 1 — page 141 — ley-168-21.pdf
Artículo 231.- Verificación, inspección o aforo físico y documental.
Es el examen físico y documental que permite al funcionario autorizado
verificar, física y documentalmente, el cumplimiento de los elementos
determinantes de la obligación tributaria aduanera, tales como
naturaleza, origen, procedencia, peso, clasificación arancelaria,
estado, cantidad, valor y demás características o condiciones que las
identifiquen e individualicen, así como el cumplimiento de las
condiciones establecidas en el régimen aduanero al cual fue declarado
las mercancías.
Párrafo I: El examen físico y documental podrá realizarse en forma
total o parcial, y deberá realizarse dentro de las ocho (8) horas
siguientes conforme al sistema de riesgo y los protocolos y
tyt><)
procedimientos elaborados para tales fines, en que las mercancías se
encuentren a disposición del funcionario aduanero autorizado que
realizará dicha verificación, salvo que por una causa extraordinaria y
de acuerdo a las características y naturaleza de las mercancías, 1
autoridad aduanera requiera un plazo mayor.
Párrafo II: Mediante reglamento podrá establecerse las condiciones y
requisitos para que un importador o exportador se beneficie de una
verificación física en sus instalaciones.
Párrafo III: Para las mercancías de las zonas francas, la verificación
física se realizará en sus instalaciones cuando corresponda.
Párrafo IV: En el caso de las exportaciones, cuando no proceda el
examen físico, es obligación del exportador o declarante correlacionar
en el sistema aduanero, el número de los sellos colocados al
contenedor o unidad de transporte o las informaciones de los
dispositivos electrónicos de seguridad, cuando corresponda.

[Ley 168-21, art. 226] Ley 168-21 de Aduanas — Artículo 226 — Funcionario y lugar para la verificación — part 1 — page 139 — ley-168-21.pdf
Artículo 226.- Funcionario y lugar para la verificación. El proceso de
verificación será realizado por funcionarios aduaneros, dentro de las
zonas de jurisdicción primarias o conforme a los niveles de riesgo de
los operadores económicos, puede realizarse en las instalaciones del
importador o consignatario, del exportador, en un depósito u otros
lugares autorizados para ello, de acuerdo con esta ley y su
reglamento.

[Ley 168-21, art. 224] Ley 168-21 de Aduanas — Artículo 224 — Procedimiento y requisitos para la verificación, afor o inspección — part 1 — page 137 — ley-168-21.pdf
Articulo 224.- Procedimiento y requisitos para la verificación, afor
o inspección. La verificación, aforo o inspección es una operación )-j
única que comprende desde la designación del funcionario aduanero que
debe realizarla, hasta el momento en que éste concluye la revisión de
la declaración, el examen físico de las mercancías, si procede, y su
liquidación, dejando registro en la Aduana de sus actuaciones.
Párrafo I: Los actos que conforman la verificación, aforo o
inspección, incluyendo el reconocimiento físico de las mercancías, su
revisión documental o prescindencia de cualquier acto inmediato de
verificación, se deberán fijar mediante el uso de metodologías de
análisis de riesgo, sin perjuicio del ejercicio de los controles a
posteriori y permanentes a que está facultada la autoridad aduanera.
Párrafo II: Cuando proceda el aforo o la verificación física, esta
podrá realizarse mediante la inspección intrusiva o constatación
física de las mercancías o mediante cronológica de inspección no
intrusiva. i
Párrafo III: En el caso de las exportaciones, cuando no proceda el
examen físico, es obligación del exportador o declarante correlacionar,
en el sistema aduanero, el número de los sellos colocados al
contenedor o unidad de transporte o las informaciones de los
dispositivos electrónicos de seguridad, cuando corresponda.

[Decreto 755-22, art. 75] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 75 — Verificación o reconocimiento de las mercancías — part 1 — page 34 — decreto-755-22.pdf
ARTÍCULO 75. Verificación o reconocimiento de las mercancías. Para la verificación o
reconocimiento físico de las mercancías se requerirá la presencia del importador, consignatario o
exportador para que asistan personalmente o por medio de un apoderado o representante a dicho
proceso. Dicha notificación deberá ser realizada dentro de un (1) día hábil de haberse seleccionado
la carga por medio del sistema informático de la DGA. Al notificar, se deberá tener constancia de
Ííáí^
recibo, hora y fecha en que fue recibida. La fecha y hora de la verificación se determinará de
acuerdo con el programa o calendario de inspección.
PÁRRAFO. En caso de que el importador, consignatario, exportador o su representante no
comparezca al reconocimiento de la mercancía la DGA procederá con el proceso de verificación,
concluido el mismo, les notificará el resultado.

[Ley 168-21, art. 236] Ley 168-21 de Aduanas — Artículo 236 — Aprobación del resultado de inspección — part 1 — page 143 — ley-168-21.pdf
Artículo 236.- Aprobación del resultado de inspección. La Aduana
aprobará el resultado de inspección en los siguientes casos:
Lytí>
1) Cuando proceda aforo documental y se establezca la conformidad
entre lo declarado y los documentos que sustentan la declaración;
2) Cuando proceda verificación física y no se encontraren diferencias
entre la información declarada y el resultado de la inspección; y,
3) Cuando la Aduana detecte las diferencias surgidas del aforo y
registre el resultado de inspección, sin perjuicio de las sanciones
que correspondan como consecuencia de las faltas cometidas. tt
```

</details>

<details>
<summary>Search 3: tarifa cobro servicio verificacion instalaciones distancia kilometros</summary>

```text
[Decreto 755-22, art. 283] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 283 — part 1 — page 122 — decreto-755-22.pdf
ARTÍCULO 283. Mediante reglamento se establecerá la tasa a ser cobrada a los contribuyentes
por los servicios prestados a través del Sistema de Ventanilla Única de Comercio Exterior, la cual
será específica, deberá limitarse al costo aproximado del servicio prestado y no debe ser utilizada
para gravar las importaciones o exportaciones con propósitos impositivos. Esta tasa será ajustada
por inflación y tiene un objetivo exclusivo de garantizar el autosostenimiento de la ventanilla
única.

[Decreto 755-22, art. 49] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 49 — Procedimiento de fiscalización a operadores de comercio exterior en sus instalaciones o fiscalización por visita de fiscalización — part 1 — page 24 — decreto-755-22.pdf
ARTÍCULO 49. Procedimiento de fiscalización a operadores de comercio exterior en sus
instalaciones o fiscalización por visita de fiscalización. Los órganos fiscalizadores, si lo
consideran de lugar, pueden proceder a realizar una visita de fiscalización a un operador aduanero
en sus instalaciones, sin necesidad de orden judicial. Dicha visita debe realizarse conforme a las
disposiciones que se indican en la Ley de Aduanas y en este Reglamento. De igual forma, se
pueden efectuar visitas de fiscalización posterior en las oficinas de agentes de aduanas o
representante, contables y otras de los operadores aduaneros y personas relacionadas.
PÁRRAFO. En los casos de establecimientos comerciales cerrados, así como cuando se trate del
domicilio particular del contribuyente o agente, se requerirá para su ingreso, una orden de
autorización a ingresar o allanamiento expedido por el órgano judicial competente.

[Ley 168-21, art. 232] Ley 168-21 de Aduanas — Artículo 232 — part 1 — page 142 — ley-168-21.pdf
Artículo 232.- Aforo o Verificación física en las instalaciones del
exportador, en una zona primaria distinta de aquella de la Aduana de
salida o en un depósito aduanero. Cuando proceda la verificación
física, y la misma fuera a realizarse en las instalaciones del
exportador, en una zona primaria distinta de aquella de la Aduana de
salida o en un depósito aduanero, el exportador, deberá coordinar con
la administración de Aduana de salida o depósito aduanero donde se
encuentren las mercancías (fiscal, de reexportación, logístico o de
consolidación) , y los organismos paraaduaneros que correspondan según
el tipo y naturaleza de las mercancías, el día y la hora de la
verificación, de acuerdo con el protocolo de inspección conjunta.

[Ley 168-21, art. 226] Ley 168-21 de Aduanas — Artículo 226 — Funcionario y lugar para la verificación — part 1 — page 139 — ley-168-21.pdf
Artículo 226.- Funcionario y lugar para la verificación. El proceso de
verificación será realizado por funcionarios aduaneros, dentro de las
zonas de jurisdicción primarias o conforme a los niveles de riesgo de
los operadores económicos, puede realizarse en las instalaciones del
importador o consignatario, del exportador, en un depósito u otros
lugares autorizados para ello, de acuerdo con esta ley y su
reglamento.

[Decreto 755-22, art. 294] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 294 — De las visitas de verificación — part 1 — page 127 — decreto-755-22.pdf
ARTÍCULO 294. De las visitas de verificación. A los fines de comprobar el cumplimiento
continuo de las condiciones y requisitos por parte del Operador Lconómico Autorizado, los
Especialistas OLA podrán, durante la vigencia de la autorización, realizar, previa notificación, las
visitas de verificación de cumplimiento que consideren necesarias, sin perjuicio del
establecimiento de mecanismos distintos de comprobación que pudieren ser utilizados.
```

</details>
