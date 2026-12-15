(() => {
  "use strict";

  /* Menú móvil accesible */
  const navToggle = document.querySelector("[data-nav-toggle]");
  const nav = document.querySelector("[data-nav]");
  const navLabel = document.querySelector("[data-nav-label]");

  if (navToggle && nav) {
    const setOpen = (open, { returnFocus = false } = {}) => {
      nav.classList.toggle("is-open", open);
      document.body.classList.toggle("nav-open", open);
      navToggle.setAttribute("aria-expanded", String(open));
      if (navLabel) {
        navLabel.textContent = open ? "Cerrar" : "Menú";
      }
      if (!open && returnFocus) {
        navToggle.focus();
      }
    };

    navToggle.addEventListener("click", () => {
      const isOpen = navToggle.getAttribute("aria-expanded") === "true";
      setOpen(!isOpen);
    });

    nav.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => setOpen(false));
    });

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && nav.classList.contains("is-open")) {
        setOpen(false, { returnFocus: true });
      }
    });

    document.addEventListener("click", (event) => {
      if (
        nav.classList.contains("is-open") &&
        !nav.contains(event.target) &&
        !navToggle.contains(event.target)
      ) {
        setOpen(false);
      }
    });

    window.addEventListener("resize", () => {
      if (window.matchMedia("(min-width: 901px)").matches && nav.classList.contains("is-open")) {
        setOpen(false);
      }
    });
  }

  /* Copiar correo de contacto */
  const copyButtons = document.querySelectorAll("[data-copy-email]");
  copyButtons.forEach((button) => {
    button.addEventListener("click", async () => {
      const value = button.getAttribute("data-copy-email");
      const status = document.querySelector("[data-copy-status]");
      if (!value) return;

      let copied = false;
      try {
        if (navigator.clipboard && window.isSecureContext) {
          await navigator.clipboard.writeText(value);
          copied = true;
        }
      } catch (error) {
        copied = false;
      }

      if (!copied) {
        const helper = document.createElement("textarea");
        helper.value = value;
        helper.setAttribute("readonly", "");
        helper.style.position = "fixed";
        helper.style.top = "-1000px";
        helper.style.opacity = "0";
        document.body.appendChild(helper);
        helper.select();
        try {
          copied = document.execCommand("copy");
        } catch (error) {
          copied = false;
        }
        helper.remove();
      }

      if (status) {
        status.textContent = copied
          ? `Correo copiado: ${value}`
          : `No se pudo copiar automáticamente. Selecciona el correo y cópialo.`;
        window.clearTimeout(status._timer);
        if (copied) {
          status._timer = window.setTimeout(() => {
            status.textContent = "";
          }, 4500);
        }
      }
    });
  });

  /* Revelado discreto al hacer scroll */
  const reveals = document.querySelectorAll("[data-reveal]");
  const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  if (reveals.length && "IntersectionObserver" in window && !prefersReducedMotion) {
    const observer = new IntersectionObserver(
      (entries, obs) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            obs.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -36px 0px" }
    );

    reveals.forEach((element) => {
      element.classList.add("reveal");
      observer.observe(element);
    });
  }
})();
