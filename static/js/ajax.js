function like(slug, id){
    var like = document.getElementById("like")
    var count = document.getElementById("count")
    $.get(`/blog/like/${slug}/${id}`).then(response => {
        if(response["response"] === "liked"){
            like.className = "fa fa-heart"
            count.innerText = Number(count.innerText) + 1
        }else{
            like.className = "fa fa-heart-o"
            count.innerText = Number(count.innerText) - 1
        }
    })
}