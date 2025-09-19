$(document).ready(function (){
    eel.expose(DisplayMessage)
    function DisplayMessage(message) {
        $(".siri-message li:first").text(message);
        $('.siri-message').textillate('start');
    }

    eel.expose(ShadowHood)
    function ShadowHood() {
        $("#Oval").attr("hidden", false);
        $("#SiriWave").attr("hidden", true)
    }
});