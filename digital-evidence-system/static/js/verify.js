function selectEvidence(id, hash, element) {
    // store values in hidden inputs
    document.getElementById('selectedId').value = id;
    document.getElementById('originalHash').value = hash;

    // show step 2
    document.getElementById('step2').style.display = 'block';

    // scroll to step 2 smoothly
    document.getElementById('step2').scrollIntoView({ behavior: 'smooth' });

    // highlight selected item
    document.querySelectorAll('.evidence-item').forEach(item => {
        item.classList.remove('selected');
    });
    element.classList.add('selected');
}

// filter evidence list
document.getElementById('filterInput').addEventListener('input', function() {
    const query = this.value.toLowerCase();
    document.querySelectorAll('.evidence-item').forEach(item => {
        const text = item.textContent.toLowerCase();
        item.style.display = text.includes(query) ? '' : 'none';
    });
});