const locationButton = document.getElementById("currentLocationBtn");
const mapButton = document.getElementById("mapLocationBtn");

let map = null;
let marker = null;


// -----------------------------
// Current Location
// -----------------------------

locationButton.addEventListener("click", function () {

    if (!navigator.geolocation) {
        alert("Geolocation is not supported by your browser.");
        return;
    }

    locationButton.textContent = "📍 Getting location...";
    locationButton.disabled = true;

    navigator.geolocation.getCurrentPosition(
        function (position) {

            const latitude = position.coords.latitude;
            const longitude = position.coords.longitude;

            document.getElementById("latitude").value = latitude;
            document.getElementById("longitude").value = longitude;

            locationButton.textContent = "✅ Location Added";
            locationButton.disabled = false;

            // Move map to current location
            if (map) {
                map.setView([latitude, longitude], 13);

                if (marker) {
                    marker.setLatLng([latitude, longitude]);
                } else {
                    marker = L.marker([latitude, longitude])
                        .addTo(map)
                        .bindPopup("Current Location")
                        .openPopup();
                }
            }
        },

        function () {

            locationButton.textContent = "📍 Use Current Location";
            locationButton.disabled = false;

            alert("Unable to get your location. Please allow location access.");
        }
    );
});


// -----------------------------
// Map Picker
// -----------------------------

mapButton.addEventListener("click", function () {

    if (typeof L === "undefined") {
        alert("Map library could not be loaded.");
        return;
    }

    // Create map only once
    if (!map) {

        const latitude =
            parseFloat(document.getElementById("latitude").value) || 20;

        const longitude =
            parseFloat(document.getElementById("longitude").value) || 78;

        map = L.map("map").setView(
            [latitude, longitude],
            5
        );

        L.tileLayer(
            "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
            {
                attribution: "&copy; OpenStreetMap contributors"
            }
        ).addTo(map);


        // Click on map
        map.on("click", function (event) {

            const selectedLatitude =
                event.latlng.lat.toFixed(6);

            const selectedLongitude =
                event.latlng.lng.toFixed(6);


            // Put coordinates into form
            document.getElementById("latitude").value =
                selectedLatitude;

            document.getElementById("longitude").value =
                selectedLongitude;


            // Remove old marker
            if (marker) {
                map.removeLayer(marker);
            }


            // Add new marker
            marker = L.marker([
                selectedLatitude,
                selectedLongitude
            ])
                .addTo(map)
                .bindPopup(
                    "Selected Hazard Location"
                )
                .openPopup();

        });

    }

    // Make sure map displays correctly
    setTimeout(function () {
        map.invalidateSize();
    }, 200);

});
const imageInput = document.getElementById("image");
const imagePreview = document.getElementById("imagePreview");

if (imageInput && imagePreview) {
    imageInput.addEventListener("change", function () {

        const file = imageInput.files[0];

        if (!file) {
            imagePreview.style.display = "none";
            return;
        }

        const imageURL = URL.createObjectURL(file);

        imagePreview.src = imageURL;
        imagePreview.style.display = "block";
    });
}