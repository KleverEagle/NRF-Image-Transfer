#include <SPI.h>
#include <nRF24L01.h>
#include <RF24.h>

RF24 radio(4,5);
const byte address[6] = "IMG01";

const uint32_t image_size = 710;
const uint16_t total_packets = (image_size + 29) / 30;


uint8_t packet[32];
uint8_t request[32];

uint32_t remaining;

void setup(){

  Serial.begin(115200);

  radio.begin();
  radio.setDataRate(RF24_2MBPS);
  radio.setPALevel(RF24_PA_LOW);

  radio.setAutoAck(true);
  radio.setRetries(3,5);

  radio.openWritingPipe(address);
  radio.openReadingPipe(0,address);

  radio.stopListening();

  // Serial.println("RX ready");
}

void loop(){

  for(uint16_t id = 0; id <= total_packets; id++){

    bool received = false;

    while(!received){

      request[0] = 0;
      request[1] = id >> 8;
      request[2] = id & 0xFF;

      radio.write(request,32);

      radio.startListening();

      unsigned long start = millis();

      while(millis() - start < 20){

        if(radio.available()){

          radio.read(packet,32);

          uint16_t pid = (packet[1] << 8) | packet[2];

          if(packet[0] == 1 && pid == id){

            uint32_t index = id * 29;

            if(image_size - index < 29)
                remaining = image_size - index;
            else
                remaining = 29;

            Serial.write(&packet[3], remaining);
            received = true;
            break;
          }
        }
      }

      radio.stopListening();

      // if(!received){
      //   Serial.print("Retry packet ");
      //   Serial.println(id);
      // }
    }

    // float progress = (id * 100.0) / total_packets;

    // Serial.print("Progress ");
    // Serial.println(progress);
  }

  // Serial.println("Image complete");

  while(true);
}