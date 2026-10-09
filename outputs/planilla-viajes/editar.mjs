import fs from "node:fs/promises";
import {FileBlob,SpreadsheetFile} from "@oai/artifact-tool";
const dir="/Users/ceferinocastrocastro/Huerto2027/outputs/planilla-viajes";
const w=await SpreadsheetFile.importXlsx(await FileBlob.load(dir+"/Gastos_de_viaje.xlsx"));
const s=w.worksheets.getItem("Gastos de viaje");
s.getRange("D19:D20").conditionalFormats.deleteAll();
s.getRange("A1:F40").clear({applyTo:"all"});
s.getRange("A1:B31").format.font={name:"Arial",size:11};
s.getRange("A1:B31").format.rowHeight=25;
s.getRange("A1:A31").format.columnWidth=44;
s.getRange("B1:B31").format.columnWidth=20;
s.getRange("C1:D32").format.columnWidth=12;
s.getRange("A2").values=[["Gastos de viaje"]];
s.getRange("A2").format.font={size:16,bold:true};
const groups=[
[4,"Verónica",[["Pasaje Santiago–México",319212],["Impuesto de ingreso a México",52000],["Estadía, 1 día",5000],["Préstamo para pasaje de bus",7900]],384112],
[12,"Rosa Neipan",[["Impuesto de ingreso a México",52000],["Estadía, 1 día",15000],["Préstamo para pasaje de bus",7900]],74900],
[19,"Román Huellanca",[["Pasaje Lima–México",268331]],268331],
[24,"Edgardo",[["2 maletas",144219]],144219]];
for(const [r,name,data,expected] of groups){
s.getRange("A"+r+":B"+r).values=[[name,null]];
s.getRange("A"+r+":B"+r).format={fill:"#284B63",font:{bold:true,color:"#FFFFFF"}};
s.getRange("A"+(r+1)+":B"+(r+1)).values=[["Concepto","Monto"]];
s.getRange("A"+(r+1)+":B"+(r+1)).format={fill:"#EEF2F5",font:{bold:true}};
const start=r+2,end=start+data.length-1,total=end+1;
s.getRange("A"+start+":B"+end).values=data;
s.getRange("A"+total).values=[["Total"]];
s.getRange("B"+total).formulas=[["=SUM(B"+start+":B"+end+")"]];
s.getRange("A"+total+":B"+total).format={fill:"#E4EDF3",font:{bold:true}};
s.getRange("B"+start+":B"+total).setNumberFormat("#,##0");
}
s.getRange("A30").values=[["Fuente: imagen manuscrita. Moneda no indicada."]];
s.getRange("A31").values=[["Por confirmar: apellidos de Rosa y Román, y nombre/monto de Edgardo."]];
s.getRange("A30:D31").format.font={name:"Arial",size:10,color:"#666666"};
w.recalculate();
for(const [c,e] of [["B10",384112],["B17",74900],["B22",268331],["B27",144219]]){const v=s.getRange(c).values[0][0];if(v!==e)throw Error(c+":"+v);console.log(c,v);}
const p=await w.render({sheetName:s.name,range:"A1:D32",scale:1,format:"png"});
await fs.writeFile(dir+"/vista.png",new Uint8Array(await p.arrayBuffer()));
await(await SpreadsheetFile.exportXlsx(w)).save(dir+"/Gastos_de_viaje.xlsx");
