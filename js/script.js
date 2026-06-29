document.getElementById("cambiaTextoButton").addEventListener("click", function() {
    this.innerText = 'Cerrar sesión'
});

document.getElementById("esconderButton").addEventListener("click", function() {
    this.remove()
});

let cantidadMeGustaGato = 22
document.getElementById("mostrarAlarmaGatoButton").addEventListener("click", function() {
    alert("Gato Atigrado was liked")
    cantidadMeGustaGato = cantidadMeGustaGato + 1
    this.innerText = cantidadMeGustaGato + " me gusta"
});

let cantidadMeGustaGolden = 45
document.getElementById("mostrarAlarmaGoldenButton").addEventListener("click", function() {
    alert("Golden Retrieve was liked")
    cantidadMeGustaGolden = cantidadMeGustaGolden + 1
    this.innerText = cantidadMeGustaGolden + " me gusta"
});
