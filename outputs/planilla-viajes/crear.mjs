import fs from 'node:fs/promises';
import {Workbook, SpreadsheetFile} from '@oai/artifact-tool';
const dir='/Users/ceferinocastrocastro/Huerto2027/outputs/planilla-viajes';
const w=Workbook.create();
const s=w.worksheets.add('Gastos de viaje');
s.showGridLines=false;
s.getRange('A1:F24').format.font={name:'Arial',size:11};
s.getRange('A1:F24').format.rowHeight=25;
s.getRange('A2').values=[['Gastos de viaje']];
s.getRange('A2').format.font={size:16,bold:true};
s.getRange('A4').values=[['Fuente: imagen manuscrita adjunta. Moneda no indicada.']];
s.getRange('A6:D15').values=[
 ['Persona','Concepto','Monto','Observaciones'],
 ['Verónica','Pasaje Santiago–México',319212,'Lectura del monto por confirmar.'],
 ['Verónica','Impuesto de ingreso a México',52000,''],
 ['Verónica','Estadía, 1 día',5000,'Palabra anterior a «estadía» poco legible.'],
 ['Verónica','Préstamo para pasaje de bus',7500,''],
 ['Rosa Neipan','Impuesto de ingreso a México',52000,'Nombre y apellido por confirmar.'],
 ['Rosa Neipan','Estadía, 1 día',15000,'Nombre y apellido por confirmar.'],
 ['Rosa Neipan','Préstamo para pasaje de bus',7900,'Nombre y apellido por confirmar.'],
 ['Román Huellanca','Pasaje Lima–México',268331,'Apellido por confirmar.'],
 ['Edgardo','2 maletas',144219,'Nombre y monto por confirmar.']
];
s.getRange('A18:E18').values=[['Persona','Total calculado','Subtotal manuscrito','Diferencia','Observaciones']];
s.getRange('A19:A23').values=[['Verónica'],['Rosa Neipan'],['Román Huellanca'],['Edgardo'],['Total general']];
for(let r=19;r<=22;r++)s.getRange(`B${r}`).formulas=[[`=SUMIFS(C7:C15,A7:A15,A${r})`]];
s.getRange('C19:C20').values=[[384112],[74900]];
s.getRange('D19:D20').formulas=[['=C19-B19'],['=C20-B20']];
s.getRange('E19').values=[['Subtotal manuscrito de lectura dudosa.']];
s.getRange('B23').formulas=[['=SUM(B19:B22)']];
s.getRange('C7:C15').setNumberFormat('#,##0');
s.getRange('B19:D23').setNumberFormat('#,##0');
s.getRange('A6:D6').format={fill:'#284B63',font:{bold:true,color:'#FFFFFF'}};
s.getRange('A18:E18').format={fill:'#284B63',font:{bold:true,color:'#FFFFFF'}};
s.getRange('A23:B23').format={fill:'#E4EDF3',font:{bold:true}};
s.getRange('D19:D20').conditionalFormats.add('cellIs',{operator:'notEqual',formula:0,format:{fill:'#FFF0C2',font:{color:'#9C5700',bold:true}}});
for(const [col,width] of [['A',25],['B',39],['C',24],['D',55],['E',48]]) s.getRange(`${col}1:${col}24`).format.columnWidth=width;
s.getRange('A6:D6').format.horizontalAlignment='center';
s.getRange('A18:E18').format.horizontalAlignment='center';
w.recalculate();
console.log((await w.inspect({kind:'table',range:"'Gastos de viaje'!A19:D23",include:'values,formulas',tableMaxRows:5,tableMaxCols:4})).ndjson);
console.log((await w.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#NUM!',options:{useRegex:true,maxResults:10}})).ndjson);
const p=await w.render({sheetName:s.name,range:'A1:E24',scale:1,format:'png'});
await fs.writeFile(`${dir}/vista.png`,new Uint8Array(await p.arrayBuffer()));
await (await SpreadsheetFile.exportXlsx(w)).save(`${dir}/Gastos_de_viaje.xlsx`);
