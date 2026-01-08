/*<script>
function searchStation(){
  let input = document.getElementById("searchBox").value.toLowerCase();
  let stations = document.getElementsByClassName("station");

  for(let i=0;i<stations.length;i++){
    let city = stations[i].getAttribute("data-city");

    if(city.includes(input)){
      stations[i].style.display = "block";
    } else {
      stations[i].style.display = "none";
    }
  }
}

// 👉 Registration page redirect
{% comment %} function openRegister(city, station){
  window.location.href =
    "u_sign_up.html?city=" + city + "&station=" + station; {% endcomment %}
    //window.location.href = "{% url 'e_wallet' %}";
{% comment %} } {% endcomment %}
function openRegister(city, station) {
    window.location.href = "/u_sign_up/?city=" + city + "&station=" + station;
}
</script>*/
