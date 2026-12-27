
const uploadBtn = document.getElementById("uploadBtn");
const askBtn = document.getElementById("askBtn");
const status = document.getElementById("status");

const pdfFile = document.getElementById("pdfFile");
const fileName = document.getElementById("fileName");
const dropArea = document.getElementById("dropArea");

const questionInput = document.getElementById("question");
const answerBox = document.getElementById("answer");
const welcomeState = document.getElementById("welcomeState");

const speakBtn = document.getElementById("speakBtn");
const audioPlayer = document.getElementById("audioPlayer");

let currentAnswer = "";


// SELECT PDF

pdfFile.addEventListener("change", () => {

    const file = pdfFile.files[0];

    if (file) {
        fileName.textContent = "📄 " + file.name;
    } else {
        fileName.textContent = "No file selected";
    }

});


// DRAG AND DROP

dropArea.addEventListener("dragover", (event) => {

    event.preventDefault();
    dropArea.classList.add("drag-over");

});

dropArea.addEventListener("dragleave", () => {

    dropArea.classList.remove("drag-over");

});

dropArea.addEventListener("drop", (event) => {

    event.preventDefault();
    dropArea.classList.remove("drag-over");

    const file = event.dataTransfer.files[0];

    if (!file) return;

    if (file.type !== "application/pdf") {
        status.textContent = "❌ Please select a PDF file.";
        return;
    }

    const transfer = new DataTransfer();
    transfer.items.add(file);

    pdfFile.files = transfer.files;

    fileName.textContent = "📄 " + file.name;
    status.textContent = "";

});


// UPLOAD PDF

uploadBtn.addEventListener("click", async () => {

    const file = pdfFile.files[0];

    if (!file) {
        status.textContent = "Please select a PDF first.";
        return;
    }

    if (file.type !== "application/pdf") {
        status.textContent = "Please select a valid PDF.";
        return;
    }

    const formData = new FormData();
    formData.append("file", file);

    uploadBtn.disabled = true;
    uploadBtn.textContent = "Uploading...";

    status.textContent = "📄 Uploading your study material...";

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/upload",
            {
                method: "POST",
                body: formData
            }
        );

        if (!response.ok) {
            throw new Error("Upload failed");
        }

        const data = await response.json();

        status.textContent = "✅ " + data.message;

    } catch (error) {

        console.error(error);
        status.textContent = "❌ Upload failed. Please try again.";

    } finally {

        uploadBtn.disabled = false;
        uploadBtn.innerHTML = "<span>↑</span> Upload Study Material";

    }

});


// ASK QUESTION

async function askQuestion() {

    const question = questionInput.value.trim();

    if (!question) {
        questionInput.focus();
        return;
    }

    welcomeState.style.display = "none";

    answerBox.style.display = "block";
    answerBox.textContent = "🤖 EduSaarthi is thinking...";

    currentAnswer = "";

    speakBtn.style.display = "none";
    audioPlayer.style.display = "none";
    audioPlayer.pause();
    audioPlayer.removeAttribute("src");

    askBtn.disabled = true;
    askBtn.textContent = "Thinking...";

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/ask",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    question: question
                })
            }
        );

        if (!response.ok) {
            throw new Error("Unable to get answer");
        }

        const data = await response.json();

        currentAnswer = data.answer;

        answerBox.textContent = currentAnswer;

        speakBtn.style.display = "inline-block";

    } catch (error) {

        console.error(error);

        answerBox.textContent =
            "❌ Unable to generate an answer. Please check your backend and try again.";

    } finally {

        askBtn.disabled = false;
        askBtn.innerHTML = 'Ask <span>➤</span>';

    }

}


// ASK BUTTON

askBtn.addEventListener("click", askQuestion);


// PRESS ENTER TO ASK

questionInput.addEventListener("keydown", (event) => {

    if (event.key === "Enter") {
        askQuestion();
    }

});


// TEXT TO SPEECH - BULBUL

speakBtn.addEventListener("click", async () => {

    if (!currentAnswer) return;

    try {

        speakBtn.disabled = true;
        speakBtn.textContent = "Generating audio...";

        const response = await fetch(
            "http://127.0.0.1:8000/speak",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    text: currentAnswer
                })
            }
        );

        if (!response.ok) {
            throw new Error("Speech generation failed");
        }

        const audioBlob = await response.blob();

        const audioUrl = URL.createObjectURL(audioBlob);

        audioPlayer.src = audioUrl;
        audioPlayer.style.display = "block";

        await audioPlayer.play();

    } catch (error) {

        console.error(error);
        alert("Unable to generate speech. Please try again.");

    } finally {

        speakBtn.disabled = false;
        speakBtn.textContent = "🔊 Listen to Answer";

    }

});



const micBtn = document.getElementById("micBtn");
const micStatus = document.getElementById("micStatus");

let mediaRecorder;
let audioChunks = [];
let micStream;

micBtn.addEventListener("click", async () => {

    if (mediaRecorder && mediaRecorder.state === "recording") {
        mediaRecorder.stop();
        micBtn.textContent = "🎤";
        micBtn.disabled = true;
        return;
    }

    try {
        micStream = await navigator.mediaDevices.getUserMedia({
            audio: true
        });

        audioChunks = [];
        mediaRecorder = new MediaRecorder(micStream);

        mediaRecorder.ondataavailable = (event) => {
            if (event.data.size > 0) {
                audioChunks.push(event.data);
            }
        };

        mediaRecorder.onstop = async () => {
            micStatus.textContent = "Converting speech to text...";

            const audioBlob = new Blob(audioChunks, {
                type: mediaRecorder.mimeType
            });

            const extension = audioBlob.type.includes("webm")
                ? "webm"
                : "ogg";

            const formData = new FormData();
            formData.append("file", audioBlob, `question.${extension}`);

            try {
                const response = await fetch(
                    "http://127.0.0.1:8000/transcribe",
                    {
                        method: "POST",
                        body: formData
                    }
                );

                if (!response.ok) {
                    throw new Error("Transcription failed");
                }

                const data = await response.json();
                questionInput.value = data.transcript;

                micStatus.textContent =
                    "Speech converted! Click Ask to get your answer.";

            } catch (error) {
                console.error(error);
                micStatus.textContent =
                    "Unable to convert speech. Please try again.";
            } finally {
                micStream.getTracks().forEach(track => track.stop());
                micBtn.disabled = false;
            }
        };

        mediaRecorder.start();
        micBtn.textContent = "⏹";
        micStatus.textContent = "Recording... Click again to stop.";

    } catch (error) {
        console.error(error);
        micStatus.textContent = "Please allow microphone access.";
    }
});