(function () {
    "use strict";

    // State lives on <html> and motion uses the Web Animations API, so nothing
    // here ends up in the markup saved by the website editor.
    const root = document.documentElement;

    function start() {
        const header = document.querySelector(".cf-header");
        if (header) {
            const wrap = document.getElementById("wrapwrap");
            const onScroll = () => {
                const top = Math.max(window.scrollY, wrap ? wrap.scrollTop : 0);
                root.classList.toggle("cf-scrolled", top > 20);
            };
            // Capture: Odoo may scroll #wrapwrap instead of the window.
            document.addEventListener("scroll", onScroll, { passive: true, capture: true });
            onScroll();

            const toggle = header.querySelector(".cf-menu-toggle");
            toggle.addEventListener("click", () => {
                const open = root.classList.toggle("cf-menu-open");
                toggle.setAttribute("aria-expanded", String(open));
            });
        }

        if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
            return;
        }
        const observer = new IntersectionObserver((entries) => {
            for (const entry of entries) {
                if (entry.isIntersecting) {
                    observer.unobserve(entry.target);
                    entry.target.animate(
                        [{ opacity: 0, transform: "translateY(24px)" }, { opacity: 1, transform: "none" }],
                        { duration: 600, easing: "ease-out" }
                    );
                }
            }
        });
        document.querySelectorAll(".cf-reveal").forEach((el) => observer.observe(el));
    }

    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", start);
    } else {
        start();
    }
})();
