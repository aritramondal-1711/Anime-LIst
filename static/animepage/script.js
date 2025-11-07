let addform=document.getElementById("addform")
let showhide_btn=document.getElementById("showhide");

function ShowHide(){
    let Display_Set=addform.style.display;
    console.log("Display: "+Display_Set);
    if(Display_Set!="none"){
        addform.style.display="none"
        showhide_btn.innerHTML="⭐ Show Add Form ⭐"
    }
    else{
        addform.style.display="flex"
        showhide_btn.innerHTML="❌ Hide Add Form ❌"
    }
}