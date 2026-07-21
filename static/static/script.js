// Elements
const camera = document.getElementById("camera");
const cameraBtn = document.getElementById("cameraBtn");
const statusText = document.getElementById("status");

// Camera Function
async function startCamera() {

    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
        statusText.innerHTML = "❌ Camera is not supported on this browser.";
        return;
    }

    try {

        const stream = await navigator.mediaDevices.getUserMedia({
            video: {
                facingMode: "user"
            },
            audio: false
        });

        camera.srcObject = stream;

        statusText.innerHTML = "✅ Camera permission granted.";

        cameraBtn.style.display = "none";

    } catch (error) {

        console.error(error);

        statusText.innerHTML =
            "❌ Camera permission denied.";

    }

}

// Button Click
cameraBtn.addEventListener("click", startCamera);

// Stop Camera (Optional)
function stopCamera() {

    if (!camera.srcObject) return;

    camera.srcObject.getTracks().forEach(track => {
        track.stop();
    });

    camera.srcObject = null;

    cameraBtn.style.display = "block";

    statusText.innerHTML = "Camera stopped.";

}

// Stop camera when page is closed
window.addEventListener("beforeunload", stopCamera);

// Stop camera when page becomes hidden
document.addEventListener("visibilitychange", () => {

    if (document.hidden) {
        stopCamera();
    }

});
