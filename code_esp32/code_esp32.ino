#include<WiFi.h>
#include<SPI.h>
#include<MFRC522.h>
#include<HTTPClient.h>
#include <tinyxml2.h>
#define rst 22
#define sda 5
const char * ssid="JAZI";
const char * password="jazi123456789";
MFRC522 mfrc522(sda,rst);
HTTPClient connexion_app_backend;
String getTag(){
  if(!mfrc522.PICC_IsNewCardPresent())
  {
    Serial.println("Pas de carte RFID presente");
    return "";
  }
  if(!mfrc522.PICC_ReadCardSerial()){
    Serial.println("Erreur de lecture de carte");
    return "";
  }
  String tag="";
  for(byte i=0;i<mfrc522.uid.size;i++){
    if(mfrc522.uid.uidByte[i]<0x10)
      tag=tag+0;
    tag=tag+String(mfrc522.uid.uidByte[i],HEX);
  }
  return tag;
}

void setup() {
  // put your setup code here, to run once:
  Serial.begin(115200);
  while(!Serial){
  }
  Serial.println("Begin SPI...");
  SPI.begin();
  Serial.println("Init RFID");
  mfrc522.PCD_Init();
  WiFi.begin(ssid,password);
  while(WiFi.status()!=WL_CONNECTED){
    Serial.println("erreur de connexion wifi");
    delay(2000);
  }
}

void loop() {
  // put your main code here, to run repeatedly:
  String tag=getTag();
  Serial.println("tag= "+tag);
  if(tag!=""){
    enregistrer_tag_employee(tag);
  }
  ///Serial.println(tag);
  delay(2000);

}
void enregistrer_tag_employee(String tag){
  connexion_app_backend.begin("http://192.168.1.11:1002/tagRFID");
  connexion_app_backend.addHeader("Content-Type","text/xml;charset=utf-8");
  connexion_app_backend.addHeader("SOAPAction","ajoutCarte");
  tinyxml2::XMLDocument donnees;
  tinyxml2::XMLDeclaration *entete_xml=donnees.NewDeclaration("xml version=\"1.0\" encoding=\"utf-8\"");
  donnees.InsertFirstChild(entete_xml);
  tinyxml2::XMLElement *enveloppe=donnees.NewElement("soapenv:Envelope");
  enveloppe->SetAttribute("xmlns:soapenv","http://schemas.xmlsoap.org/soap/envelope/");
  enveloppe->SetAttribute("xmlns:web","http://WebServices.projet_service_web_soap.sem31.org/");
  tinyxml2::XMLElement *header = donnees.NewElement("soapenv:Header");
  enveloppe->InsertEndChild(header);
  tinyxml2::XMLElement *body = donnees.NewElement("soapenv:Body");
  enveloppe->InsertEndChild(body);
  tinyxml2::XMLElement *operation = donnees.NewElement("web:ajoutCarte");
  tinyxml2::XMLElement *arg=donnees.NewElement("arg0");
  arg->SetText(tag.c_str());
  operation->InsertEndChild(arg);
  body->InsertEndChild(operation);
  donnees.InsertEndChild(enveloppe);
  tinyxml2::XMLPrinter convertisseur_xml_chaine;
  donnees.Print(&convertisseur_xml_chaine);
  String donnees_en_chaine=convertisseur_xml_chaine.CStr();
  Serial.println(donnees_en_chaine);
  int reponse_app_backend=connexion_app_backend.POST(donnees_en_chaine);
  Serial.println(reponse_app_backend);
  if(reponse_app_backend==200)
    Serial.println("reponse= "+connexion_app_backend.getString());
  else
    Serial.println("erreur d'envoi des données");
}