# Before and after adding Norma 01-2023

Two questions about what the DGA charges for a verification at destination, asked with and without
`norma-01-2023.pdf` (Norma General 01-2023, ajuste de las tasas por servicios de la DGA) in the index.

## Before

The index holds 935 chunks: 519 from `ley-168-21.pdf`, 338 from `decreto-755-22.pdf`, 78 from `decreto-609-24.pdf`. It holds none from `norma-01-2023.pdf`, which is in `corpus/` but has not been added.

The answers are copied from `eval/answers.jsonl` as the evaluation saved them: model `gemini-3.5-flash-lite`, retrieval
`vector:5`, prompt `f8f0032be21a`. Both are the fixed refusal.
Under each search are the passages it returned, in the order returned, and their full text.

### q36

**Question**

> ¿Cuánto cobra la DGA por realizar una verificación a destino en las instalaciones del importador?

**Agent's answer**

> No puedo responder a esta pregunta con los documentos disponibles. Consulte a su agente de aduanas.

**Passages retrieved** (1 search, 5 passages, 5 different articles)

Search 1: `¿Cuánto cobra la DGA por realizar una verificación a destino en las instalaciones del importador?`

1. [Decreto 755-22, art. 173] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 173 — Verificación en las instalaciones del importador o consignatario, del exportador, en un depósito u otro lugar autorizado — part 1 — page 84 — decreto-755-22.pdf
2. [Decreto 755-22, art. 75] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 75 — Verificación o reconocimiento de las mercancías — part 1 — page 34 — decreto-755-22.pdf
3. [Ley 168-21, art. 226] Ley 168-21 de Aduanas — Artículo 226 — Funcionario y lugar para la verificación — part 1 — page 139 — ley-168-21.pdf
4. [Decreto 755-22, art. 49] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 49 — Procedimiento de fiscalización a operadores de comercio exterior en sus instalaciones o fiscalización por visita de fiscalización — part 1 — page 24 — decreto-755-22.pdf
5. [Decreto 755-22, art. 209] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 209 — part 1 — page 96 — decreto-755-22.pdf

<details>
<summary>Full text of the 5 passages of search 1 (q36)</summary>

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

[Ley 168-21, art. 226] Ley 168-21 de Aduanas — Artículo 226 — Funcionario y lugar para la verificación — part 1 — page 139 — ley-168-21.pdf
Artículo 226.- Funcionario y lugar para la verificación. El proceso de
verificación será realizado por funcionarios aduaneros, dentro de las
zonas de jurisdicción primarias o conforme a los niveles de riesgo de
los operadores económicos, puede realizarse en las instalaciones del
importador o consignatario, del exportador, en un depósito u otros
lugares autorizados para ello, de acuerdo con esta ley y su
reglamento.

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

[Decreto 755-22, art. 209] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 209 — part 1 — page 96 — decreto-755-22.pdf
ARTÍCULO 209. El sistema informático de la DGA validará la información, calculará y
comunicará por la misma vía el resultado de la liquidación.
```

</details>

### q37

**Question**

> ¿Cuánto cobra la DGA por una verificación a destino de un contenedor de 40 pies en un almacén situado a 35 km de la administración aduanera de salida?

**Agent's answer**

> No puedo responder a esta pregunta con los documentos disponibles. Consulte a su agente de aduanas.

**Passages retrieved** (3 searches, 15 passages, 11 different articles)

Search 1: `¿Cuánto cobra la DGA por una verificación a destino de un contenedor de 40 pies en un almacén situado a 35 km de la administración aduanera de salida?`

1. [Decreto 755-22, art. 173] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 173 — Verificación en las instalaciones del importador o consignatario, del exportador, en un depósito u otro lugar autorizado — part 1 — page 84 — decreto-755-22.pdf
2. [Decreto 755-22, art. 75] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 75 — Verificación o reconocimiento de las mercancías — part 1 — page 34 — decreto-755-22.pdf
3. [Ley 168-21, art. 231] Ley 168-21 de Aduanas — Artículo 231 — Verificación, inspección o aforo físico y documental — part 1 — page 141 — ley-168-21.pdf
4. [Decreto 755-22, art. 46] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 46 — Procedimiento de fiscalización de gabinete — part 1 — page 22 — decreto-755-22.pdf
5. [Ley 168-21, art. 226] Ley 168-21 de Aduanas — Artículo 226 — Funcionario y lugar para la verificación — part 1 — page 139 — ley-168-21.pdf

<details>
<summary>Full text of the 5 passages of search 1 (q37)</summary>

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

Search 2: `"verificación a destino" costo tarifa "kilómetros" aduanas`

1. [Ley 168-21, art. 231] Ley 168-21 de Aduanas — Artículo 231 — Verificación, inspección o aforo físico y documental — part 1 — page 141 — ley-168-21.pdf
2. [Ley 168-21, art. 226] Ley 168-21 de Aduanas — Artículo 226 — Funcionario y lugar para la verificación — part 1 — page 139 — ley-168-21.pdf
3. [Ley 168-21, art. 224] Ley 168-21 de Aduanas — Artículo 224 — Procedimiento y requisitos para la verificación, afor o inspección — part 1 — page 137 — ley-168-21.pdf
4. [Decreto 755-22, art. 75] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 75 — Verificación o reconocimiento de las mercancías — part 1 — page 34 — decreto-755-22.pdf
5. [Ley 168-21, art. 236] Ley 168-21 de Aduanas — Artículo 236 — Aprobación del resultado de inspección — part 1 — page 143 — ley-168-21.pdf

<details>
<summary>Full text of the 5 passages of search 2 (q37)</summary>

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

Search 3: `tarifa cobro servicio verificacion instalaciones distancia kilometros`

1. [Decreto 755-22, art. 283] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 283 — part 1 — page 122 — decreto-755-22.pdf
2. [Decreto 755-22, art. 49] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 49 — Procedimiento de fiscalización a operadores de comercio exterior en sus instalaciones o fiscalización por visita de fiscalización — part 1 — page 24 — decreto-755-22.pdf
3. [Ley 168-21, art. 232] Ley 168-21 de Aduanas — Artículo 232 — part 1 — page 142 — ley-168-21.pdf
4. [Ley 168-21, art. 226] Ley 168-21 de Aduanas — Artículo 226 — Funcionario y lugar para la verificación — part 1 — page 139 — ley-168-21.pdf
5. [Decreto 755-22, art. 294] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 294 — De las visitas de verificación — part 1 — page 127 — decreto-755-22.pdf

<details>
<summary>Full text of the 5 passages of search 3 (q37)</summary>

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

## After

`norma-01-2023.pdf` was added through the agent, with `uv run python main.py ask "Añade el documento corpus/norma-01-2023.pdf al corpus."`, and approved by typing yes at the terminal.
The index then held 943 chunks, 8 of them from the norm, and 8 embeddings were sent to make them.

The two questions were then asked again through the agent, once each, with the same model, retrieval setting and prompt
as before (`gemini-3.5-flash-lite`, `vector:5`, `f8f0032be21a`). A separate throwaway cache was used, so the
answers saved in `eval/answers.jsonl` were neither reused nor changed.

### q36

**Question**

> ¿Cuánto cobra la DGA por realizar una verificación a destino en las instalaciones del importador?

**Agent's answer**

> Las tarifas por verificaciones a destino varían según el tipo, tamaño de la carga y la distancia en kilómetros desde el punto de origen hasta las instalaciones del importador [Norma 01-2023, PRIMERO]:
>
> * **Contenedores de 40' o 45':**
>   * 0-30 km: RD$ 3,750.00 [Norma 01-2023, PRIMERO]
>   * 31-100 km (y tramos intermedios): RD$ 6,000.00 [Norma 01-2023, PRIMERO]
>   * Más de 100 km hasta >200 km: RD$ 6,000.00 [Norma 01-2023, PRIMERO]
>
> * **Contenedores Flat Rack de 20':**
>   * 0-30 km: RD$ 3,000.00 [Norma 01-2023, PRIMERO]
>   * 31-100 km (y tramos intermedios): RD$ 4,500.00 [Norma 01-2023, PRIMERO]
>   * Más de 100 km hasta >200 km: RD$ 4,500.00 [Norma 01-2023, PRIMERO]
>
> * **Contenedores Flat Rack de 40':**
>   * 0-30 km: RD$ 3,750.00 [Norma 01-2023, PRIMERO]
>   * 31-100 km (y tramos intermedios): RD$ 6,000.00 [Norma 01-2023, PRIMERO]
>   * Más de 100 km hasta >200 km: RD$ 6,000.00 [Norma 01-2023, PRIMERO]
>
> * **Mercancías sueltas en contenedores de 20':**
>   * 0-30 km: RD$ 3,000.00 [Norma 01-2023, PRIMERO]
>   * 31-100 km (y tramos intermedios): RD$ 4,500.00 [Norma 01-2023, PRIMERO]
>   * Más de 100 km hasta >200 km: RD$ 4,500.00 [Norma 01-2023, PRIMERO]

**Citations:** `[Norma 01-2023, PRIMERO]`

**Passages retrieved** (1 search, 5 passages, 5 of them from `norma-01-2023.pdf`, 1 different article)

Search 1: `¿Cuánto cobra la DGA por realizar una verificación a destino en las instalaciones del importador?`

1. [Norma 01-2023, PRIMERO] Norma General 01-2023, ajuste de las tasas por servicios de la DGA — PRIMERO — part 4 — page 6 — norma-01-2023.pdf
2. [Norma 01-2023, PRIMERO] Norma General 01-2023, ajuste de las tasas por servicios de la DGA — PRIMERO — part 3 — page 6 — norma-01-2023.pdf
3. [Norma 01-2023, PRIMERO] Norma General 01-2023, ajuste de las tasas por servicios de la DGA — PRIMERO — part 5 — page 6 — norma-01-2023.pdf
4. [Norma 01-2023, PRIMERO] Norma General 01-2023, ajuste de las tasas por servicios de la DGA — PRIMERO — part 2 — page 6 — norma-01-2023.pdf
5. [Norma 01-2023, PRIMERO] Norma General 01-2023, ajuste de las tasas por servicios de la DGA — PRIMERO — part 1 — page 6 — norma-01-2023.pdf

<details>
<summary>Full text of the 5 passages of search 1 (q36, after)</summary>

```text
[Norma 01-2023, PRIMERO] Norma General 01-2023, ajuste de las tasas por servicios de la DGA — PRIMERO — part 4 — page 6 — norma-01-2023.pdf
PRIMERO: En cumplimiento de lo que disponen el artículo 13 párrafo II y el
artículo 61, párrafo de la Ley de Aduanas 168-21, se ajustan por inflación las
tasas por la prestación de los servicios brindados por la DGA, como se describen
a continuación:
Servicios a ser Ajustados
NOMBRE DE SERVICIO MONEDA COSTO
VERIFICACIÓNES A DESTINO PARA CONTENEDORES FLAT RACK 20' CON DISTANCIA DE 61-100 KM RD$ 4,500.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES FLAT RACK 40' CON DISTANCIA DE >200 KM RD$ 6,000.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES FLAT RACK 40' CON DISTANCIA DE 0-30 KM RD$ 3,750.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES FLAT RACK 40' CON DISTANCIA DE 101-200 KM RD$ 6,000.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES FLAT RACK 40' CON DISTANCIA DE 31-60 KM RD$ 6,000.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES FLAT RACK 40' CON DISTANCIA DE 61-100 KM RD$ 6,000.00
VERIFICACIÓNES A DESTINO PARA MERCANCÍAS SUELTAS EN CONTENEDORES DE 20' CON DISTANCIA DE >200 KM RD$ 4,500.00
VERIFICACIÓNES A DESTINO PARA MERCANCÍAS SUELTAS EN CONTENEDORES DE 20' CON DISTANCIA DE 0-30 KM RD$ 3,000.00
VERIFICACIÓNES A DESTINO PARA MERCANCÍAS SUELTAS EN CONTENEDORES DE 20' CON DISTANCIA DE 101-200 KM RD$ 4,500.00
VERIFICACIÓNES A DESTINO PARA MERCANCÍAS SUELTAS EN CONTENEDORES DE 20' CON DISTANCIA DE 31-60 KM RD$ 4,500.00
VERIFICACIÓNES A DESTINO PARA MERCANCÍAS SUELTAS EN CONTENEDORES DE 20' CON DISTANCIA DE 61-100 KM RD$ 4,500.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES 40' O 45' CON DISTANCIA DE >200 KM RD$ 4,000.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES 40' O 45' CON DISTANCIA DE 0-30 KM RD$ 2,500.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES 40' O 45' CON DISTANCIA DE 101-200 KM RD$ 4,000.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES 40' O 45' CON DISTANCIA DE 31-60 KM RD$ 4,000.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES 40' O 45' CON DISTANCIA DE 61-100 KM RD$ 4,000.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES FLAT RACK 20' CON DISTANCIA DE >200 KM RD$ 3,000.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES FLAT RACK 20' CON DISTANCIA DE 0-30 KM RD$ 2,000.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES FLAT RACK 20' CON DISTANCIA DE 101-200 KM RD$ 3,000.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES FLAT RACK 20' CON DISTANCIA DE 31-60 KM RD$ 3,000.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES FLAT RACK 20' CON DISTANCIA DE 61-100 KM RD$ 3,000.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES FLAT RACK 40' CON DISTANCIA DE >200 KM RD$ 4,000.00

[Norma 01-2023, PRIMERO] Norma General 01-2023, ajuste de las tasas por servicios de la DGA — PRIMERO — part 3 — page 6 — norma-01-2023.pdf
PRIMERO: En cumplimiento de lo que disponen el artículo 13 párrafo II y el
artículo 61, párrafo de la Ley de Aduanas 168-21, se ajustan por inflación las
tasas por la prestación de los servicios brindados por la DGA, como se describen
a continuación:
Servicios a ser Ajustados
NOMBRE DE SERVICIO MONEDA COSTO
MODIFICACION -LICENCIA ZONA FRANCA COMERCIAL RD$ 19,350.00
PERMISO DE IMPORTACIÓN RD$ 258.00
PRORROGA CERTIFICACIÓN EXPORTACIÓN DESPERDICIOS DE METALES RD$ 6,000.00
RECONEXIÓN RD$ 12,913.00
RECONEXIÓN DE INTERCONEXIÓN DE REDES RD$ 2,682.20
REGISTRO AGENTES CONSIGNATARIOS DE NAVES RD$ 7,500.00
RENOVACIÓN CERTIFICACIÓN EXPORTACIÓN DESPERDICIOS DE METALES RD$ 112,000.00
RENOVACIÓN CERTIFICADO DIGITAL RD$ 1,200.00
RENOVACIÓN DE LICENCIA DE EMPRESAS OPERADORAS LOGÍSTICA RD$ 61,500.00
RENOVACIÓN LICENCIA DE EMPRESAS ZONAS FRANCAS COMERCIALES RD$ 40,500.00
SERVICIO CONEXIÓN DEPÓSITO RD$ 90,300.00
SERVICIO INSPECCIÓN EXPORTACIÓN DE METALES RD$ 2,250.00
SOLICITUD CONSOLIDADORES DE CARGAS RD$ 42,900.00
SOLICITUD DE CORRECCIÓN POR DECLARACIÓN (DE 1 A 5) RD$ 6,450.00
SOLICITUD DE CORRECCIÓN POR DECLARACIÓN (DE 6 A 10) RD$ 12,900.00
SOLICITUD DE CORRECCIÓN POR DECLARACIÓN (MAS DE 10) RD$ 53,644.00
SOLICITUD HABILITACIÓN CENTRO LOGÍSTICO RD$ 117,000.00
SOLICITUD HABILITACIÓN PARA OPERADORES CENTRO LOGÍSTICO RD$ 68,500.00
SOLICITUD PARA OPERAR COMO REGIMEN DE REEXPORTACIÓN RD$ 38,700.00
SOLICITUD REGISTRO DE DEALERS RD$ 42,900.00
SOLICITUD REGISTRO DE TITULARES RD$ 1,500.00
SOLICITUD SERVICIO DE CORREO EXPRESO RD$ 42,900.00
TASA POR SERVICIO CONEXIÓN (COBRO ESPECIAL) RD$ 91,203.77
TASA POR SERVICIOS DE CONEXIÓN RD$ 60,000.00
TRANSFERENCIA DE LICENCIA DE ADUANAS RD$ 35,100.00
TRATADO REPÚBLICA DOMINICANA Y PANAMA CERTIFICADO DE ORIGEN RD$ 300.00
VENTA DE SERVICIOS DE FIRMA DIGITAL RD$ 5,400.00
VERIFICACIÓN DE HIDROCARBUROS (SLUDGE Y SLOP) US$ 90.30
VERIFICACIÓNES A DESTINO PARA CONTENEDORES 40' O 45' CON DISTANCIA DE >200 KM RD$ 6,000.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES 40' O 45' CON DISTANCIA DE 0-30 KM RD$ 3,750.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES 40' O 45' CON DISTANCIA DE 101-200 KM RD$ 6,000.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES 40' O 45' CON DISTANCIA DE 31-60 KM RD$ 6,000.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES 40' O 45' CON DISTANCIA DE 61-100 KM RD$ 6,000.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES FLAT RACK 20' CON DISTANCIA DE >200 KM RD$ 4,500.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES FLAT RACK 20' CON DISTANCIA DE 0-30 KM RD$ 3,000.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES FLAT RACK 20' CON DISTANCIA DE 101-200 KM RD$ 4,500.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES FLAT RACK 20' CON DISTANCIA DE 31-60 KM RD$ 4,500.00

[Norma 01-2023, PRIMERO] Norma General 01-2023, ajuste de las tasas por servicios de la DGA — PRIMERO — part 5 — page 6 — norma-01-2023.pdf
PRIMERO: En cumplimiento de lo que disponen el artículo 13 párrafo II y el
artículo 61, párrafo de la Ley de Aduanas 168-21, se ajustan por inflación las
tasas por la prestación de los servicios brindados por la DGA, como se describen
a continuación:
Servicios a ser Ajustados
NOMBRE DE SERVICIO MONEDA COSTO
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES FLAT RACK 40' CON DISTANCIA DE 0-30 KM RD$ 2,500.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES FLAT RACK 40' CON DISTANCIA DE 101-200 KM RD$ 4,000.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES FLAT RACK 40' CON DISTANCIA DE 31-60 KM RD$ 4,000.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES FLAT RACK 40' CON DISTANCIA DE 61-100 KM RD$ 4,000.00
VERIFICACIÓNES EN ORIGEN PARA MERCANCÍAS SUELTAS EN CONTENEDORES DE 20' CON DISTANCIA DE >200 KM RD$ 3,000.00
VERIFICACIÓNES EN ORIGEN PARA MERCANCÍAS SUELTAS EN CONTENEDORES DE 20' CON DISTANCIA DE 0-30 KM RD$ 2,000.00
VERIFICACIÓNES EN ORIGEN PARA MERCANCÍAS SUELTAS EN CONTENEDORES DE 20' CON DISTANCIA DE 101-200 KM RD$ 3,000.00
VERIFICACIÓNES EN ORIGEN PARA MERCANCÍAS SUELTAS EN CONTENEDORES DE 20' CON DISTANCIA DE 31-60 KM RD$ 3,000.00
VERIFICACIÓNES EN ORIGEN PARA MERCANCÍAS SUELTAS EN CONTENEDORES DE 20' CON DISTANCIA DE 61-100 KM RD$ 3,000.00

[Norma 01-2023, PRIMERO] Norma General 01-2023, ajuste de las tasas por servicios de la DGA — PRIMERO — part 2 — page 6 — norma-01-2023.pdf
PRIMERO: En cumplimiento de lo que disponen el artículo 13 párrafo II y el
artículo 61, párrafo de la Ley de Aduanas 168-21, se ajustan por inflación las
tasas por la prestación de los servicios brindados por la DGA, como se describen
a continuación:
Servicios a ser Ajustados
NOMBRE DE SERVICIO MONEDA COSTO
CUSTODIO ESPECIAL-12 HORAS RD$ 2,580.00
DESPACHO CARGA CONSOLIDADA IMPORTADA POR KILO O FRACCIÓN DE KILO US$ 0.37
DESPACHO CONTENEDORES IMPORTADOS DE 20 PIES US$ 110.31
DESPACHO CONTENEDORES IMPORTADOS DE 40 Y 45 PIES US$ 147.07
DESPACHO DE VEHÍCULOS US$ 147.07
DESPACHO MERCANCÍAS SUELTAS O A GRANEL POR TM US$ 0.74
DUA DE EXPORTACIÓN RD$ 300.00
DUA DE IMPORTACIÓN RD$ 258.26
EMISION NUEVA LICENCIA ZONAS FRANCAS COMERCIALES RD$ 129,000.00
ENTREGA PROVISIONAL RD$ 150.00
EXONERACION MATERIA PRIMA, MAQUINARIAS Y EQUIPOS LEY 56-07 CNZF RD$ 1,920.00
FORMULARIO (LEY 1493 DE MUNDANZA) RD$ 450.00
FORMULARIO (LEY 168 PARA VEHÍCULO) RD$ 450.00
FORMULARIO CERTIFICACIÓN DE ORIGEN (EUR 1) RD$ 300.00
FORMULARIO CERTIFICADO DE ORIGEN CARICOM RD$ 300.00
FORMULARIO DE REEXPORTACIÓN (3182) RD$ 150.00
FORMULARIO F-49 Y F-50 DE EXONERACIONES RD$ 1,920.00
FORMULARIO PREINSPECCIÓN RD$ 129.00
FORMULARIO TRATADO DE LIBRE COMERCIO (TLC) RD$ 450.00
HOMOLOGACION DE EQUIPOS DE TELECOMUNICACIONES RD$ 12,822.00
INCINERACION Y DESTRUCCION DE MERCANCÍAS CON DISTANCIA DE 0-30 KM RD$ 858.40
INCINERACION Y DESTRUCCION DE MERCANCÍAS CON DISTANCIA DE 101-150 KM RD$ 1,346.80
INCINERACION Y DESTRUCCION DE MERCANCÍAS CON DISTANCIA DE 151-200 KM RD$ 1,731.60
INCINERACION Y DESTRUCCION DE MERCANCÍAS CON DISTANCIA DE 201-250 KM RD$ 2,308.80
INCINERACION Y DESTRUCCION DE MERCANCÍAS CON DISTANCIA DE 251-300 KM RD$ 2,886.00
INCINERACION Y DESTRUCCION DE MERCANCÍAS CON DISTANCIA DE 31-60 KM RD$ 962.00
INCINERACION Y DESTRUCCION DE MERCANCÍAS CON DISTANCIA DE 61-100 KM RD$ 1,154.40
INFORMACIONES ESTADISTICAS BASE DE DATOS RD$ 85,800.00
INFORMACIONES ESTADISTICAS PARTIDAS ARANCELARIAS RD$ 960.96
INFORMACIONES ESTADISTICAS POR CAPÍTULO RD$ 8,580.00
INFORMACIONES ESTADISTICAS RNC (IMPORTACIONES) RD$ 2,860.00
INSPECCIÓN EMPRESA LEY 56-07 RD$ 12,900.00
INSPECCIÓN NUEVA EMPRESA DE ZONA FRANCA RD$ 6,450.00
INSPECCIÓN NUEVA EMPRESA DE ZONA FRANCA ESPECIAL O DE SERVICIO RD$ 12,900.00
INSPECCIÓN NUEVO PARQUE DE ZONA RD$ 25,800.00
INSTALACIÓN DE SERVICIO RD$ 129,130.00
LICENCIA AGENTE ADUANAL RD$ 45,000.00
LICENCIA PARA OPERAR COMO CENTRO LOGÍSTICO RD$ 117,000.00
LICENCIA PARA OPERAR COMO DEPÓSITO DE CONSOLIDACION DE CARGAS RD$ 35,100.00
LICENCIA PARA OPERAR COMO DEPÓSITO DE REEXPORTACIÓN RD$ 35,100.00
LICENCIA PARA OPERAR COMO DEPÓSITO FISCAL RD$ 42,900.00
LICENCIA PARA OPERAR COMO EMPRESA OPERADORA LOGÍSTICA RD$ 58,500.00

[Norma 01-2023, PRIMERO] Norma General 01-2023, ajuste de las tasas por servicios de la DGA — PRIMERO — part 1 — page 6 — norma-01-2023.pdf
PRIMERO: En cumplimiento de lo que disponen el artículo 13 párrafo II y el
artículo 61, párrafo de la Ley de Aduanas 168-21, se ajustan por inflación las
tasas por la prestación de los servicios brindados por la DGA, como se describen
a continuación:
Servicios a ser Ajustados
NOMBRE DE SERVICIO MONEDA COSTO
ADQUISICIÓN CERTIFICADO DIGITAL RD$ 4,000.00
CAMBIO DE VINCULACIÓN DE USUARIO SUSCRITO RD$ 750.00
CERTIFICACIÓN CLASIFICACIÓN ARANCELARIA RD$ 750.00
CERTIFICACIÓN DE CHASIS ADICIONALES RD$ 286.00
CERTIFICACIÓN DE EXPORTACIÓN 01 MES A 06 MESES RD$ 715.00
CERTIFICACIÓN DE EXPORTACIÓN 07 MESES EN ADELANTE RD$ 1,430.00
CERTIFICACIÓN DE HIDROCARBUROS RD$ 1,430.00
CERTIFICACIÓN DE IMPORTACIÓN 01 MES A 06 MESES RD$ 715.00
CERTIFICACIÓN DE NO DEUDA RD$ 715.00
CERTIFICACIÓN DE REGISTRO RD$ 715.00
CERTIFICACIÓN DE SALDO DE ACUERDO DE PAGO RD$ 1,430.00
CERTIFICACIÓN DECLARACIÓN LEY 158-01 ADICIONALES RD$ 286.00
CERTIFICACIÓN DECLARACIONES LEY 158-01 RD$ 715.00
CERTIFICACIÓN EXPORTACIÓN DESPERDICIOS DE METALES RD$ 112,000.00
CERTIFICACIÓN OTCA RD$ 1,500.00
CERTIFICACIÓN PAGO DE IMPUESTOS RD$ 715.00
CERTIFICACIÓN PAGO DE ITBIS RD$ 715.00
CERTIFICACIÓN PARA FINES JUDICIALES RD$ 750.00
CERTIFICACIÓN PARA PRIMERA PLACA RD$ 715.00
CERTIFICACIÓN PRIMER CHASIS RD$ 715.00
CERTIFICACIÓN REINTEGRO DE CHEQUES RD$ 715.00
CERTIFICADO DE CIRCULACIÓN DE MERCANCÍAS EUR-1 NO. A (REINO UNIDO Y CARIFORUM) RD$ 450.00
CERTIFICADO DE NO OBJECIÓN IMPORTACIÓN AJUARES PERSONALES USADOS RD$ 896.00
CERTIFICADO DE NO OBJECIÓN IMPORTACIÓN PUERTO REPUESTOS Y EQUIPOS USADOS RD$ 1,152.00
CERTIFICADO NO OBJECIÓN A LA IMPORTACIÓN SANIDAD ANIMAL RD$ 2,682.20
CIRCULACION DE MERCANCÍA (EUR 1) // GOODS CIRCULATION (1 EURO) RD$ 450.00
CONTRATO DE CONEXIÓN RD$ 143,000.00
CORRECCIÓN MANIFIESTO SOLICITADA DESPUÉS DE 10 DÍAS DE LA LLEGADA DEL MEDIO DE TRANSPORTE RD$ 13,411.00
CORRECCIÓN MANIFIESTO SOLICITADA HASTA 10 DÍAS DESPUÉS DE LA LLEGADA DEL MEDIO DE TRANSPORTE RD$ 2,682.20
CRUCE DE FRONTERA - CAMIONES DE RD A HAITÍ RD$ 700.00
CRUCE DE FRONTERA - CONTENEDORES DE RD A HAITÍ RD$ 1,000.00
CRUCE DE FRONTERA - VEHÍCULOS DE TURISMO DE RD A HAITÍ RD$ 700.00
CUSTODIA TRÁNSITO DE MERCANCÍAS CON DISTANCIA DE 0-30 KM RD$ 870.00
CUSTODIA TRÁNSITO DE MERCANCÍAS CON DISTANCIA DE 101-150 KM RD$ 1,365.00
CUSTODIA TRÁNSITO DE MERCANCÍAS CON DISTANCIA DE 151-200 KM RD$ 1,755.00
CUSTODIA TRÁNSITO DE MERCANCÍAS CON DISTANCIA DE 201-250 KM RD$ 2,340.00
CUSTODIA TRÁNSITO DE MERCANCÍAS CON DISTANCIA DE 251-300 KM RD$ 2,925.00
CUSTODIA TRÁNSITO DE MERCANCÍAS CON DISTANCIA DE 31-60 KM RD$ 975.00
CUSTODIA TRÁNSITO DE MERCANCÍAS CON DISTANCIA DE 61-100 KM RD$ 1,170.00
```

</details>

### q37

**Question**

> ¿Cuánto cobra la DGA por una verificación a destino de un contenedor de 40 pies en un almacén situado a 35 km de la administración aduanera de salida?

**Agent's answer**

> La tasa aplicable para una verificación a destino de un contenedor de 40 pies a una distancia de 31 a 60 km es de RD$ 6,000.00 [Norma 01-2023, PRIMERO].

**Citations:** `[Norma 01-2023, PRIMERO]`

**Passages retrieved** (1 search, 5 passages, 5 of them from `norma-01-2023.pdf`, 1 different article)

Search 1: `¿Cuánto cobra la DGA por una verificación a destino de un contenedor de 40 pies en un almacén situado a 35 km de la administración aduanera de salida?`

1. [Norma 01-2023, PRIMERO] Norma General 01-2023, ajuste de las tasas por servicios de la DGA — PRIMERO — part 4 — page 6 — norma-01-2023.pdf
2. [Norma 01-2023, PRIMERO] Norma General 01-2023, ajuste de las tasas por servicios de la DGA — PRIMERO — part 5 — page 6 — norma-01-2023.pdf
3. [Norma 01-2023, PRIMERO] Norma General 01-2023, ajuste de las tasas por servicios de la DGA — PRIMERO — part 3 — page 6 — norma-01-2023.pdf
4. [Norma 01-2023, PRIMERO] Norma General 01-2023, ajuste de las tasas por servicios de la DGA — PRIMERO — part 2 — page 6 — norma-01-2023.pdf
5. [Norma 01-2023, PRIMERO] Norma General 01-2023, ajuste de las tasas por servicios de la DGA — PRIMERO — part 1 — page 6 — norma-01-2023.pdf

<details>
<summary>Full text of the 5 passages of search 1 (q37, after)</summary>

```text
[Norma 01-2023, PRIMERO] Norma General 01-2023, ajuste de las tasas por servicios de la DGA — PRIMERO — part 4 — page 6 — norma-01-2023.pdf
PRIMERO: En cumplimiento de lo que disponen el artículo 13 párrafo II y el
artículo 61, párrafo de la Ley de Aduanas 168-21, se ajustan por inflación las
tasas por la prestación de los servicios brindados por la DGA, como se describen
a continuación:
Servicios a ser Ajustados
NOMBRE DE SERVICIO MONEDA COSTO
VERIFICACIÓNES A DESTINO PARA CONTENEDORES FLAT RACK 20' CON DISTANCIA DE 61-100 KM RD$ 4,500.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES FLAT RACK 40' CON DISTANCIA DE >200 KM RD$ 6,000.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES FLAT RACK 40' CON DISTANCIA DE 0-30 KM RD$ 3,750.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES FLAT RACK 40' CON DISTANCIA DE 101-200 KM RD$ 6,000.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES FLAT RACK 40' CON DISTANCIA DE 31-60 KM RD$ 6,000.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES FLAT RACK 40' CON DISTANCIA DE 61-100 KM RD$ 6,000.00
VERIFICACIÓNES A DESTINO PARA MERCANCÍAS SUELTAS EN CONTENEDORES DE 20' CON DISTANCIA DE >200 KM RD$ 4,500.00
VERIFICACIÓNES A DESTINO PARA MERCANCÍAS SUELTAS EN CONTENEDORES DE 20' CON DISTANCIA DE 0-30 KM RD$ 3,000.00
VERIFICACIÓNES A DESTINO PARA MERCANCÍAS SUELTAS EN CONTENEDORES DE 20' CON DISTANCIA DE 101-200 KM RD$ 4,500.00
VERIFICACIÓNES A DESTINO PARA MERCANCÍAS SUELTAS EN CONTENEDORES DE 20' CON DISTANCIA DE 31-60 KM RD$ 4,500.00
VERIFICACIÓNES A DESTINO PARA MERCANCÍAS SUELTAS EN CONTENEDORES DE 20' CON DISTANCIA DE 61-100 KM RD$ 4,500.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES 40' O 45' CON DISTANCIA DE >200 KM RD$ 4,000.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES 40' O 45' CON DISTANCIA DE 0-30 KM RD$ 2,500.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES 40' O 45' CON DISTANCIA DE 101-200 KM RD$ 4,000.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES 40' O 45' CON DISTANCIA DE 31-60 KM RD$ 4,000.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES 40' O 45' CON DISTANCIA DE 61-100 KM RD$ 4,000.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES FLAT RACK 20' CON DISTANCIA DE >200 KM RD$ 3,000.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES FLAT RACK 20' CON DISTANCIA DE 0-30 KM RD$ 2,000.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES FLAT RACK 20' CON DISTANCIA DE 101-200 KM RD$ 3,000.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES FLAT RACK 20' CON DISTANCIA DE 31-60 KM RD$ 3,000.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES FLAT RACK 20' CON DISTANCIA DE 61-100 KM RD$ 3,000.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES FLAT RACK 40' CON DISTANCIA DE >200 KM RD$ 4,000.00

[Norma 01-2023, PRIMERO] Norma General 01-2023, ajuste de las tasas por servicios de la DGA — PRIMERO — part 5 — page 6 — norma-01-2023.pdf
PRIMERO: En cumplimiento de lo que disponen el artículo 13 párrafo II y el
artículo 61, párrafo de la Ley de Aduanas 168-21, se ajustan por inflación las
tasas por la prestación de los servicios brindados por la DGA, como se describen
a continuación:
Servicios a ser Ajustados
NOMBRE DE SERVICIO MONEDA COSTO
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES FLAT RACK 40' CON DISTANCIA DE 0-30 KM RD$ 2,500.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES FLAT RACK 40' CON DISTANCIA DE 101-200 KM RD$ 4,000.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES FLAT RACK 40' CON DISTANCIA DE 31-60 KM RD$ 4,000.00
VERIFICACIÓNES EN ORIGEN PARA CONTENEDORES FLAT RACK 40' CON DISTANCIA DE 61-100 KM RD$ 4,000.00
VERIFICACIÓNES EN ORIGEN PARA MERCANCÍAS SUELTAS EN CONTENEDORES DE 20' CON DISTANCIA DE >200 KM RD$ 3,000.00
VERIFICACIÓNES EN ORIGEN PARA MERCANCÍAS SUELTAS EN CONTENEDORES DE 20' CON DISTANCIA DE 0-30 KM RD$ 2,000.00
VERIFICACIÓNES EN ORIGEN PARA MERCANCÍAS SUELTAS EN CONTENEDORES DE 20' CON DISTANCIA DE 101-200 KM RD$ 3,000.00
VERIFICACIÓNES EN ORIGEN PARA MERCANCÍAS SUELTAS EN CONTENEDORES DE 20' CON DISTANCIA DE 31-60 KM RD$ 3,000.00
VERIFICACIÓNES EN ORIGEN PARA MERCANCÍAS SUELTAS EN CONTENEDORES DE 20' CON DISTANCIA DE 61-100 KM RD$ 3,000.00

[Norma 01-2023, PRIMERO] Norma General 01-2023, ajuste de las tasas por servicios de la DGA — PRIMERO — part 3 — page 6 — norma-01-2023.pdf
PRIMERO: En cumplimiento de lo que disponen el artículo 13 párrafo II y el
artículo 61, párrafo de la Ley de Aduanas 168-21, se ajustan por inflación las
tasas por la prestación de los servicios brindados por la DGA, como se describen
a continuación:
Servicios a ser Ajustados
NOMBRE DE SERVICIO MONEDA COSTO
MODIFICACION -LICENCIA ZONA FRANCA COMERCIAL RD$ 19,350.00
PERMISO DE IMPORTACIÓN RD$ 258.00
PRORROGA CERTIFICACIÓN EXPORTACIÓN DESPERDICIOS DE METALES RD$ 6,000.00
RECONEXIÓN RD$ 12,913.00
RECONEXIÓN DE INTERCONEXIÓN DE REDES RD$ 2,682.20
REGISTRO AGENTES CONSIGNATARIOS DE NAVES RD$ 7,500.00
RENOVACIÓN CERTIFICACIÓN EXPORTACIÓN DESPERDICIOS DE METALES RD$ 112,000.00
RENOVACIÓN CERTIFICADO DIGITAL RD$ 1,200.00
RENOVACIÓN DE LICENCIA DE EMPRESAS OPERADORAS LOGÍSTICA RD$ 61,500.00
RENOVACIÓN LICENCIA DE EMPRESAS ZONAS FRANCAS COMERCIALES RD$ 40,500.00
SERVICIO CONEXIÓN DEPÓSITO RD$ 90,300.00
SERVICIO INSPECCIÓN EXPORTACIÓN DE METALES RD$ 2,250.00
SOLICITUD CONSOLIDADORES DE CARGAS RD$ 42,900.00
SOLICITUD DE CORRECCIÓN POR DECLARACIÓN (DE 1 A 5) RD$ 6,450.00
SOLICITUD DE CORRECCIÓN POR DECLARACIÓN (DE 6 A 10) RD$ 12,900.00
SOLICITUD DE CORRECCIÓN POR DECLARACIÓN (MAS DE 10) RD$ 53,644.00
SOLICITUD HABILITACIÓN CENTRO LOGÍSTICO RD$ 117,000.00
SOLICITUD HABILITACIÓN PARA OPERADORES CENTRO LOGÍSTICO RD$ 68,500.00
SOLICITUD PARA OPERAR COMO REGIMEN DE REEXPORTACIÓN RD$ 38,700.00
SOLICITUD REGISTRO DE DEALERS RD$ 42,900.00
SOLICITUD REGISTRO DE TITULARES RD$ 1,500.00
SOLICITUD SERVICIO DE CORREO EXPRESO RD$ 42,900.00
TASA POR SERVICIO CONEXIÓN (COBRO ESPECIAL) RD$ 91,203.77
TASA POR SERVICIOS DE CONEXIÓN RD$ 60,000.00
TRANSFERENCIA DE LICENCIA DE ADUANAS RD$ 35,100.00
TRATADO REPÚBLICA DOMINICANA Y PANAMA CERTIFICADO DE ORIGEN RD$ 300.00
VENTA DE SERVICIOS DE FIRMA DIGITAL RD$ 5,400.00
VERIFICACIÓN DE HIDROCARBUROS (SLUDGE Y SLOP) US$ 90.30
VERIFICACIÓNES A DESTINO PARA CONTENEDORES 40' O 45' CON DISTANCIA DE >200 KM RD$ 6,000.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES 40' O 45' CON DISTANCIA DE 0-30 KM RD$ 3,750.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES 40' O 45' CON DISTANCIA DE 101-200 KM RD$ 6,000.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES 40' O 45' CON DISTANCIA DE 31-60 KM RD$ 6,000.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES 40' O 45' CON DISTANCIA DE 61-100 KM RD$ 6,000.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES FLAT RACK 20' CON DISTANCIA DE >200 KM RD$ 4,500.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES FLAT RACK 20' CON DISTANCIA DE 0-30 KM RD$ 3,000.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES FLAT RACK 20' CON DISTANCIA DE 101-200 KM RD$ 4,500.00
VERIFICACIÓNES A DESTINO PARA CONTENEDORES FLAT RACK 20' CON DISTANCIA DE 31-60 KM RD$ 4,500.00

[Norma 01-2023, PRIMERO] Norma General 01-2023, ajuste de las tasas por servicios de la DGA — PRIMERO — part 2 — page 6 — norma-01-2023.pdf
PRIMERO: En cumplimiento de lo que disponen el artículo 13 párrafo II y el
artículo 61, párrafo de la Ley de Aduanas 168-21, se ajustan por inflación las
tasas por la prestación de los servicios brindados por la DGA, como se describen
a continuación:
Servicios a ser Ajustados
NOMBRE DE SERVICIO MONEDA COSTO
CUSTODIO ESPECIAL-12 HORAS RD$ 2,580.00
DESPACHO CARGA CONSOLIDADA IMPORTADA POR KILO O FRACCIÓN DE KILO US$ 0.37
DESPACHO CONTENEDORES IMPORTADOS DE 20 PIES US$ 110.31
DESPACHO CONTENEDORES IMPORTADOS DE 40 Y 45 PIES US$ 147.07
DESPACHO DE VEHÍCULOS US$ 147.07
DESPACHO MERCANCÍAS SUELTAS O A GRANEL POR TM US$ 0.74
DUA DE EXPORTACIÓN RD$ 300.00
DUA DE IMPORTACIÓN RD$ 258.26
EMISION NUEVA LICENCIA ZONAS FRANCAS COMERCIALES RD$ 129,000.00
ENTREGA PROVISIONAL RD$ 150.00
EXONERACION MATERIA PRIMA, MAQUINARIAS Y EQUIPOS LEY 56-07 CNZF RD$ 1,920.00
FORMULARIO (LEY 1493 DE MUNDANZA) RD$ 450.00
FORMULARIO (LEY 168 PARA VEHÍCULO) RD$ 450.00
FORMULARIO CERTIFICACIÓN DE ORIGEN (EUR 1) RD$ 300.00
FORMULARIO CERTIFICADO DE ORIGEN CARICOM RD$ 300.00
FORMULARIO DE REEXPORTACIÓN (3182) RD$ 150.00
FORMULARIO F-49 Y F-50 DE EXONERACIONES RD$ 1,920.00
FORMULARIO PREINSPECCIÓN RD$ 129.00
FORMULARIO TRATADO DE LIBRE COMERCIO (TLC) RD$ 450.00
HOMOLOGACION DE EQUIPOS DE TELECOMUNICACIONES RD$ 12,822.00
INCINERACION Y DESTRUCCION DE MERCANCÍAS CON DISTANCIA DE 0-30 KM RD$ 858.40
INCINERACION Y DESTRUCCION DE MERCANCÍAS CON DISTANCIA DE 101-150 KM RD$ 1,346.80
INCINERACION Y DESTRUCCION DE MERCANCÍAS CON DISTANCIA DE 151-200 KM RD$ 1,731.60
INCINERACION Y DESTRUCCION DE MERCANCÍAS CON DISTANCIA DE 201-250 KM RD$ 2,308.80
INCINERACION Y DESTRUCCION DE MERCANCÍAS CON DISTANCIA DE 251-300 KM RD$ 2,886.00
INCINERACION Y DESTRUCCION DE MERCANCÍAS CON DISTANCIA DE 31-60 KM RD$ 962.00
INCINERACION Y DESTRUCCION DE MERCANCÍAS CON DISTANCIA DE 61-100 KM RD$ 1,154.40
INFORMACIONES ESTADISTICAS BASE DE DATOS RD$ 85,800.00
INFORMACIONES ESTADISTICAS PARTIDAS ARANCELARIAS RD$ 960.96
INFORMACIONES ESTADISTICAS POR CAPÍTULO RD$ 8,580.00
INFORMACIONES ESTADISTICAS RNC (IMPORTACIONES) RD$ 2,860.00
INSPECCIÓN EMPRESA LEY 56-07 RD$ 12,900.00
INSPECCIÓN NUEVA EMPRESA DE ZONA FRANCA RD$ 6,450.00
INSPECCIÓN NUEVA EMPRESA DE ZONA FRANCA ESPECIAL O DE SERVICIO RD$ 12,900.00
INSPECCIÓN NUEVO PARQUE DE ZONA RD$ 25,800.00
INSTALACIÓN DE SERVICIO RD$ 129,130.00
LICENCIA AGENTE ADUANAL RD$ 45,000.00
LICENCIA PARA OPERAR COMO CENTRO LOGÍSTICO RD$ 117,000.00
LICENCIA PARA OPERAR COMO DEPÓSITO DE CONSOLIDACION DE CARGAS RD$ 35,100.00
LICENCIA PARA OPERAR COMO DEPÓSITO DE REEXPORTACIÓN RD$ 35,100.00
LICENCIA PARA OPERAR COMO DEPÓSITO FISCAL RD$ 42,900.00
LICENCIA PARA OPERAR COMO EMPRESA OPERADORA LOGÍSTICA RD$ 58,500.00

[Norma 01-2023, PRIMERO] Norma General 01-2023, ajuste de las tasas por servicios de la DGA — PRIMERO — part 1 — page 6 — norma-01-2023.pdf
PRIMERO: En cumplimiento de lo que disponen el artículo 13 párrafo II y el
artículo 61, párrafo de la Ley de Aduanas 168-21, se ajustan por inflación las
tasas por la prestación de los servicios brindados por la DGA, como se describen
a continuación:
Servicios a ser Ajustados
NOMBRE DE SERVICIO MONEDA COSTO
ADQUISICIÓN CERTIFICADO DIGITAL RD$ 4,000.00
CAMBIO DE VINCULACIÓN DE USUARIO SUSCRITO RD$ 750.00
CERTIFICACIÓN CLASIFICACIÓN ARANCELARIA RD$ 750.00
CERTIFICACIÓN DE CHASIS ADICIONALES RD$ 286.00
CERTIFICACIÓN DE EXPORTACIÓN 01 MES A 06 MESES RD$ 715.00
CERTIFICACIÓN DE EXPORTACIÓN 07 MESES EN ADELANTE RD$ 1,430.00
CERTIFICACIÓN DE HIDROCARBUROS RD$ 1,430.00
CERTIFICACIÓN DE IMPORTACIÓN 01 MES A 06 MESES RD$ 715.00
CERTIFICACIÓN DE NO DEUDA RD$ 715.00
CERTIFICACIÓN DE REGISTRO RD$ 715.00
CERTIFICACIÓN DE SALDO DE ACUERDO DE PAGO RD$ 1,430.00
CERTIFICACIÓN DECLARACIÓN LEY 158-01 ADICIONALES RD$ 286.00
CERTIFICACIÓN DECLARACIONES LEY 158-01 RD$ 715.00
CERTIFICACIÓN EXPORTACIÓN DESPERDICIOS DE METALES RD$ 112,000.00
CERTIFICACIÓN OTCA RD$ 1,500.00
CERTIFICACIÓN PAGO DE IMPUESTOS RD$ 715.00
CERTIFICACIÓN PAGO DE ITBIS RD$ 715.00
CERTIFICACIÓN PARA FINES JUDICIALES RD$ 750.00
CERTIFICACIÓN PARA PRIMERA PLACA RD$ 715.00
CERTIFICACIÓN PRIMER CHASIS RD$ 715.00
CERTIFICACIÓN REINTEGRO DE CHEQUES RD$ 715.00
CERTIFICADO DE CIRCULACIÓN DE MERCANCÍAS EUR-1 NO. A (REINO UNIDO Y CARIFORUM) RD$ 450.00
CERTIFICADO DE NO OBJECIÓN IMPORTACIÓN AJUARES PERSONALES USADOS RD$ 896.00
CERTIFICADO DE NO OBJECIÓN IMPORTACIÓN PUERTO REPUESTOS Y EQUIPOS USADOS RD$ 1,152.00
CERTIFICADO NO OBJECIÓN A LA IMPORTACIÓN SANIDAD ANIMAL RD$ 2,682.20
CIRCULACION DE MERCANCÍA (EUR 1) // GOODS CIRCULATION (1 EURO) RD$ 450.00
CONTRATO DE CONEXIÓN RD$ 143,000.00
CORRECCIÓN MANIFIESTO SOLICITADA DESPUÉS DE 10 DÍAS DE LA LLEGADA DEL MEDIO DE TRANSPORTE RD$ 13,411.00
CORRECCIÓN MANIFIESTO SOLICITADA HASTA 10 DÍAS DESPUÉS DE LA LLEGADA DEL MEDIO DE TRANSPORTE RD$ 2,682.20
CRUCE DE FRONTERA - CAMIONES DE RD A HAITÍ RD$ 700.00
CRUCE DE FRONTERA - CONTENEDORES DE RD A HAITÍ RD$ 1,000.00
CRUCE DE FRONTERA - VEHÍCULOS DE TURISMO DE RD A HAITÍ RD$ 700.00
CUSTODIA TRÁNSITO DE MERCANCÍAS CON DISTANCIA DE 0-30 KM RD$ 870.00
CUSTODIA TRÁNSITO DE MERCANCÍAS CON DISTANCIA DE 101-150 KM RD$ 1,365.00
CUSTODIA TRÁNSITO DE MERCANCÍAS CON DISTANCIA DE 151-200 KM RD$ 1,755.00
CUSTODIA TRÁNSITO DE MERCANCÍAS CON DISTANCIA DE 201-250 KM RD$ 2,340.00
CUSTODIA TRÁNSITO DE MERCANCÍAS CON DISTANCIA DE 251-300 KM RD$ 2,925.00
CUSTODIA TRÁNSITO DE MERCANCÍAS CON DISTANCIA DE 31-60 KM RD$ 975.00
CUSTODIA TRÁNSITO DE MERCANCÍAS CON DISTANCIA DE 61-100 KM RD$ 1,170.00
```

</details>

### Code checks

The checks `evaluate.py` computes for an answer, on the saved answers (before) and on the new ones (after).

| check | q36 before | q36 after | q37 before | q37 after |
|---|---|---|---|---|
| answer is the fixed refusal | yes | no | yes | no |
| refused when it should, and only then | yes | no | yes | no |
| citations valid | yes | yes | yes | yes |
| cites an expected article | not applicable | not applicable | not applicable | not applicable |
| blocked by the citation guardrail | no | no | no | no |
| citations | none | [Norma 01-2023, PRIMERO] | none | [Norma 01-2023, PRIMERO] |

`eval/questions.csv` lists both questions as unanswerable, which was true of the three documents the test set was
written for. So "refused when it should" counts the two new answers as failures, and there is no expected article to
look for. Both follow from the test set, which was not changed, and not from the answers.

**Control.** q23, an unanswerable question on another topic, was asked the same way after the add. It was still
answered with the fixed refusal (2 searches, 10 passages, none from the norm).

After the test, `index/` was restored to its committed state (935 chunks, without the norm): it is the index the
evaluation in this folder was run on.

## What happened on the first attempt

The first two requests to add the document ended after one model call with no tool call, so the approval prompt
never appeared. "Añade al índice el documento corpus/norma-01-2023.pdf" was answered "El uso de la herramienta
`add_document` no está permitido, salvo que una persona lo apruebe expresamente en la terminal.", and a second
request that named the tool and promised the approval was answered with the fixed refusal.

- **Cause.** The tool was offered: in every run checked, both tools were sent with each model call. Rule 4 of `AGENTS.md` says that `add_document` "solo se
  ejecuta si una persona lo aprueba en la terminal", and nothing told the model that its own call is what makes the
  program ask that person, so it took the approval as a condition to meet before calling. With a neutral prompt and
  the same tools the model called the tool in 2 of 2 runs; with `AGENTS.md` it did not in 4 of 4.
- **Fix.** `AGENTS.md` was not changed, so the prompt version is still `f8f0032be21a`. `agent.py` now adds a note to
  the description of `add_document` that the model receives: calling the tool is how the person at the terminal is
  asked, and the document is added only if they type yes. With the note the model called the tool in 9 of 9 requests,
  in three wordings, and still only searched on ordinary questions (4 of 4). A request to add a document is also no
  longer saved in the answer cache, so repeating it asks the person again.

## Known limitation

The answer cache does not depend on the index contents: an answer is saved under its question, retrieval setting,
model and prompt version. After a document is added, a question that was asked before still returns its saved answer,
which is why the "After" answers above were asked with a separate cache.
