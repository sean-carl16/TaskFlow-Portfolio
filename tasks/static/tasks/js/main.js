// Assigns statusFilter and priorityFilter select element to a variable.
const statusFilter = document.getElementById("statusFilter")
const priorityFilter = document.getElementById("priorityFilter")
const filterNoMatch = document.getElementById("filter-nomatch");

function filterTasks() {
    const selectedStatus = statusFilter.value;
    const selectedPrority = priorityFilter.value;

    const taskRows = document.querySelectorAll(
        "tr[data-status][data-priority]"
    );

    // Visible row counter
    let visibleCount = 0;

    // Iterate through each row
    taskRows.forEach(function (row) {
        const taskStatus = row.dataset.status;
        const taskPriority = row.dataset.priority;

        const matchesStatus = 
            selectedStatus === "all" ||
            taskStatus === selectedStatus;

        const matchesPriority = 
            selectedPrority === "all" ||
            taskPriority === selectedPrority;
        
        const matchesFilters = matchesStatus && matchesPriority;

        // Hide rows if no tasks match the filters
        row.hidden = !matchesFilters;

        // If tasks match the filters, count each.
        if (matchesFilters) {
            visibleCount++;
        }
    });

    // Only show the message when existibg tasks
    // are present but non match the filters.
    filterNoMatch.hidden = 
        !(taskRows.length > 0 && visibleCount === 0);
}

// If the filters are set, execute filterTasks function if its value changes.
if (statusFilter && priorityFilter) {
    statusFilter.addEventListener("change", filterTasks);
    priorityFilter.addEventListener("change", filterTasks);
}


// Retrieve only the success and info messages so errors stay.
const alerts = document.querySelectorAll(".alert-success, .alert-info");

alerts.forEach(function (alert) {
    // Execute the code inside after 3 seconds
    setTimeout(function () {
        // Add a "fade-out" class to each alert
        alert.classList.add("fade-out");
        
        // Execute the code inside after 0.3 seconds
        setTimeout(function () {
            alert.remove(); // Delete the alert element
        }, 300); // Notification is removed from the DOM

    }, 3000); // Fade-out animation begins after overall 3.3 seconds
})