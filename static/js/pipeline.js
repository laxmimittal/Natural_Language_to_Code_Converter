const steps = document.querySelectorAll(".step");

steps.forEach((step, index) => {
step.addEventListener("click", () => {

```
    document.querySelector(".active").classList.remove("active");
    step.classList.add("active");

    document.getElementById("phaseContent").innerText =
        "Showing data for: " + step.innerText;
});
```

});
