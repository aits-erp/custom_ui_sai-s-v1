frappe.ready(() => {
    // Only redirect dashboard/home page
if (window.location.href.includes("yoursite.localhost:8000/app/home")) {
    window.location.href = "http://yoursite.localhost:8000/welcome";
}

});
