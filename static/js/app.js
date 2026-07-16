const line = document.getElementById("attackChart");

if(line){

new Chart(line,{
type:"line",
data:{
labels:["Mon","Tue","Wed","Thu","Fri","Sat","Sun"],
datasets:[{
label:"SQL Injection Attempts",
data:[2,5,3,7,10,6,12],
fill:true,
borderColor:"#00e5ff",
backgroundColor:"rgba(0,229,255,.18)",
tension:.4
}]
},
options:{
responsive:true,
plugins:{
legend:{
labels:{
color:"white"
}
}
},
scales:{
x:{
ticks:{
color:"white"
}
},
y:{
ticks:{
color:"white"
}
}
}
}
});

}

const pie=document.getElementById("pieChart");

if(pie){

new Chart(pie,{
type:"doughnut",
data:{
labels:["Blocked","Warnings","Safe"],
datasets:[{
data:[65,20,15],
backgroundColor:[
"#ef4444",
"#f59e0b",
"#10b981"
]
}]
},
options:{
plugins:{
legend:{
labels:{
color:"white"
}
}
}
}
});

}