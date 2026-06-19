// Firebase Config
const firebaseConfig = {
    apiKey: "YOUR_FIREBASE_API_KEY",
    databaseURL: "https://YOUR-PROJECT-ID-default-rtdb.firebaseio.com/"
};
firebase.initializeApp(firebaseConfig);

// DOM Elements
const valueDisplay = document.getElementById("emg-value");
const timeText = document.getElementById("time-text");
const statusIndicator = document.getElementById("status-indicator");
const alertBox = document.getElementById("alert-box");
const refreshBtn = document.getElementById("refresh-btn");

// Real-time Data Listener
firebase.database().ref('emg').on('value', (snapshot) => {
    const data = snapshot.val();
    if (data) {
        valueDisplay.textContent = data.value;
        const date = new Date(data.timestamp * 1000);
        timeText.textContent = `${date.toLocaleTimeString()} | ${date.toLocaleDateString()}`;
        statusIndicator.className = "status-indicator online";
        alertBox.style.display = data.value > 500 ? "block" : "none";
    }
});

// Manual Refresh
refreshBtn.addEventListener('click', () => {
    firebase.database().ref('emg').once('value').then(() => {
        alert(`Data refreshed at ${new Date().toLocaleTimeString()}`);
    });
});

// Connection Monitor
firebase.database().ref('.info/connected').on('value', (snapshot) => {
    statusIndicator.className = `status-indicator ${snapshot.val() ? "online" : "offline"}`;
});