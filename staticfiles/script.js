function searchJobs() {
    let jobInput = document.getElementById("jobSearch").value.toLowerCase();
    let locationInput = document.getElementById("locationSearch").value.toLowerCase();
    let jobs = document.querySelectorAll(".job-tile");

    jobs.forEach(job => {
        let title = job.querySelector(".job-title").textContent.toLowerCase();
        let company = job.querySelector(".company-name").textContent.toLowerCase();
        let location = job.querySelector(".job-location").textContent.toLowerCase();

        if ((title.includes(jobInput) || company.includes(jobInput)) && location.includes(locationInput)) {
            job.style.display = "block";
        } else {
            job.style.display = "none";
        }
    });
}
