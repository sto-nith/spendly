// main.js — students will add JavaScript here as features are built

// ------------------------------------------------------------------ //
// Video Modal                                                         //
// ------------------------------------------------------------------ //

(function() {
    const modal = document.getElementById('videoModal');
    const openBtn = document.getElementById('openVideoModal');
    const closeBtn = document.querySelector('.modal-close');
    const overlay = document.querySelector('.modal-overlay');
    const videoFrame = document.getElementById('videoFrame');

    if (!modal || !openBtn) return;

    // Store the original src to reset the iframe
    const originalSrc = videoFrame.src;

    function openModal() {
        modal.classList.add('active');
        document.body.style.overflow = 'hidden';
    }

    function closeModal() {
        modal.classList.remove('active');
        document.body.style.overflow = '';
        // Stop video by resetting the iframe src
        videoFrame.src = '';
        videoFrame.src = originalSrc;
    }

    // Open modal
    openBtn.addEventListener('click', function(e) {
        e.preventDefault();
        openModal();
    });

    // Close modal via close button
    if (closeBtn) {
        closeBtn.addEventListener('click', closeModal);
    }

    // Close modal via overlay click
    if (overlay) {
        overlay.addEventListener('click', closeModal);
    }

    // Close modal on Escape key
    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape' && modal.classList.contains('active')) {
            closeModal();
        }
    });
})();
