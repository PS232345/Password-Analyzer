// ==========================
// SHOW / HIDE PASSWORD
// ==========================

function togglePassword() {

    const passwordInput =
        document.getElementById("password");

    if (!passwordInput) return;

    if (passwordInput.type === "password") {
        passwordInput.type = "text";
    } else {
        passwordInput.type = "password";
    }
}

// ==========================
// CYBER SECURITY CHART
// ==========================

window.addEventListener("load", () => {

    const canvas =
        document.getElementById("securityChart");

    if (!canvas) return;

    const ctx = canvas.getContext("2d");

    new Chart(ctx, {

        type: "line",

        data: {

            labels: [
                "Mon",
                "Tue",
                "Wed",
                "Thu",
                "Fri",
                "Sat",
                "Sun"
            ],

            datasets: [

                {
                    label: "Security Score",

                    data: [
                        35,
                        48,
                        42,
                        65,
                        58,
                        82,
                        95
                    ],

                    borderColor: "#8b5cf6",

                    backgroundColor:
                    "rgba(139,92,246,0.25)",

                    tension: 0.45,

                    fill: true,

                    borderWidth: 3,

                    pointRadius: 4,

                    pointHoverRadius: 7
                }

            ]
        },

        options: {

            responsive: true,

            maintainAspectRatio: false,

            plugins: {

                legend: {
                    labels: {
                        color: "#ffffff"
                    }
                }
            },

            scales: {

                x: {
                    ticks: {
                        color: "#bdbdbd"
                    },

                    grid: {
                        color:
                        "rgba(255,255,255,0.05)"
                    }
                },

                y: {

                    beginAtZero: true,

                    max: 100,

                    ticks: {
                        color: "#bdbdbd"
                    },

                    grid: {
                        color:
                        "rgba(255,255,255,0.05)"
                    }
                }
            }
        }
    });
});

// ==========================
// CARD HOVER EFFECT
// ==========================

const cards =
document.querySelectorAll(".card");

cards.forEach(card => {

    card.addEventListener("mousemove", () => {

        card.style.transform =
        "translateY(-4px)";
    });

    card.addEventListener("mouseleave", () => {

        card.style.transform =
        "translateY(0px)";
    });
});

// ==========================
// GENERATOR COPY EFFECT
// ==========================

const generated =
document.querySelector(".generated-password");

if (generated) {

    generated.addEventListener(
        "click",
        () => {

            navigator.clipboard.writeText(
                generated.innerText
            );

            generated.innerText =
            "Copied Successfully ✓";

            setTimeout(() => {

                location.reload();

            }, 1200);
        }
    );
}