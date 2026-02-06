async function convertCode() {
    const fileInput = document.getElementById("fileInput");
    const output = document.getElementById("output");

    if (!fileInput.files.length) {
        alert("Please upload a Python file");
        return;
    }

    output.value = "Converting...";

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    try {
        const response = await fetch("http://127.0.0.1:5000/convert", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            output.value = "Error: " + (data.error || "Unknown error occurred");
        } else {
            output.value = data.java_code;
        }
    } catch (error) {
        console.error("Error:", error);
        output.value = "Error: Could not connect to the server. Make sure the backend is running.";
    }
}

function downloadJava() {
    const content = document.getElementById("output").value;
    const blob = new Blob([content], { type: "text/plain" });
    const link = document.createElement("a");

    // Extract public class name from content
    const match = content.match(/public\s+class\s+(\w+)/);
    let filename = "ConvertedCode.java";
    if (match && match[1]) {
        filename = match[1] + ".java";
    }

    link.href = URL.createObjectURL(blob);
    link.download = filename;
    link.click();
}
