function validateForm(){

let name = document.getElementById("name").value;
let email = document.getElementById("email").value;
let mobile = document.getElementById("mobile").value;
let department = document.getElementById("department").value;
let feedback = document.getElementById("feedback").value;
let gender = document.querySelector('input[name="gender"]:checked');

let emailPattern = /^[^ ]+@[^ ]+\.[a-z]{2,3}$/;
let mobilePattern = /^[6-9][0-9]{9}$/;

if(name == ""){
alert("Name required");
return false;
}

if(!email.match(emailPattern)){
alert("Invalid Email");
return false;
}

if(!mobilePattern.test(mobile)){
alert("Invalid Mobile Number");
return false;
}

if(!gender){
alert("Select Gender");
return false;
}

if(department == ""){
alert("Select Department");
return false;
}

if(feedback.split(" ").length < 10){
alert("Feedback must be at least 10 words");
return false;
}

alert("Feedback Submitted Successfully!");
return true;

}