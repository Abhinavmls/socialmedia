document.addEventListener("DOMContentLoaded", function () {
    const fileInput = document.querySelector("#id_image");  // for Post model
    const preview = document.createElement("img");

    preview.style.maxWidth = "200px";
    preview.style.maxHeight = "200px";
    preview.style.display = "block";
    preview.style.marginTop = "10px";

    if (fileInput) {
        fileInput.parentNode.appendChild(preview);

        fileInput.addEventListener("change", function () {
            const file = fileInput.files[0];
            if (file) {
                const reader = new FileReader();
                reader.onload = function (e) {
                    preview.src = e.target.result;
                };
                reader.readAsDataURL(file);
            } else {
                preview.src = "";
            }
        });
    }
});
