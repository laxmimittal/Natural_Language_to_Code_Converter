const flow = [
    "/lexical",
    "/syntax",
    "/semantic",
    "/ast",
    "/intermediate",
    "/optimization",
    "/target",
    "/execute"
];

const current = window.location.pathname;
const index = flow.indexOf(current);

if (index !== -1 && index < flow.length - 1) {
    setTimeout(() => {
        window.location.href = flow[index + 1];
    }, 1200);
}