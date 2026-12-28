function like(slug, id) {
    var like = document.getElementById('like');
    var count = document.getElementById('count');
    $.get(`/articles/like/${slug}/${id}`).then((response) => {
        if (response['response'] === 'liked') {
            like.className = 'fa fa-heart text-danger';
            count.innerText = Number(count.innerText) + 1;
        }else{
            like.className = 'fa fa-heart-o text-danger';
            count.innerText = Number(count.innerText) - 1;
        }
    })
}