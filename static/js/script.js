

document.addEventListener(
    "DOMContentLoaded",
    function(){

        let alerts = document.querySelectorAll(
            ".alert"
        );


        alerts.forEach(
            function(alert){

                setTimeout(
                    function(){

                        alert.style.display = "none";

                    },
                    4000
                );

            }
        );


    }
);

let checkIn = document.querySelector(
    'input[name="check_in"]'
);


let checkOut = document.querySelector(
    'input[name="check_out"]'
);



if(checkIn && checkOut){


    checkIn.addEventListener(
        "change",
        function(){


            checkOut.min = this.value;


        }
    );



    checkOut.addEventListener(
        "change",
        function(){


            if(
                checkOut.value <= checkIn.value
            ){

                alert(
                    "Check-out date must be after check-in date."
                );


                checkOut.value = "";

            }


        }
    );


}


let images = document.querySelectorAll(
    "img"
);


images.forEach(
    function(image){


        image.addEventListener(
            "load",
            function(){

                image.style.opacity = "1";

            }
        );


        image.style.opacity = "0";


        image.style.transition =
        "opacity 0.5s ease";


    }
);