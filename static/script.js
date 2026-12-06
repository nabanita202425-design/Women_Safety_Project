document.addEventListener("DOMContentLoaded", function () {
    console.log("SafeMitra AI JavaScript Connected!");

    alert("Welcome to SafeMitra AI!");
});
// Safe Mitra AI

document.addEventListener("DOMContentLoaded", function () {

    console.log("Safe Mitra AI Connected Successfully!");

});

// SOS Emergency Function

function sendSOS() {

    if (!navigator.geolocation) {
        alert("Location is not supported!");
        return;
    }

    alert("Getting your current location...");

    navigator.geolocation.getCurrentPosition(
        function(position) {

            let latitude = position.coords.latitude;
            let longitude = position.coords.longitude;

            let locationLink =
                "https://www.google.com/maps?q="
                + latitude + "," + longitude;

            alert("Your location: " + locationLink);

        },

        function() {
            alert("Please allow location permission!");
        }
    );

}
function startSOS() {
    if (!navigator.geolocation) {
        alert("Location is not supported.");
        return;
    }

    navigator.geolocation.getCurrentPosition(
        function(position) {
            const latitude = position.coords.latitude;
            const longitude = position.coords.longitude;

            alert(
                "Location detected!\nLatitude: " +
                latitude + "\nLongitude: " + longitude
            );
        },
        function() {
            alert("Please allow location permission.");
        }
    );
}