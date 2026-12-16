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

void identification_employee(){
  String id=getTag();
  if(id==""){
    delay(2000);
    return;
  }
  Serial.println("ok rfid");
  connexion_app_backend.setReuse(false);
  connexion_app_backend.begin("http://192.168.1.11:1001/employee");
  connexion_app_backend.addHeader("Content-Type","text/xml;charset=utf-8");
  connexion_app_backend.addHeader("SOAPAction","getEmployee");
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
  tinyxml2::XMLElement *operation = donnees.NewElement("web:getEmployee");
  tinyxml2::XMLElement *arg=donnees.NewElement("arg0");
  arg->SetText(id.c_str());
  operation->InsertEndChild(arg);
  body->InsertEndChild(operation);
  donnees.InsertEndChild(enveloppe);
  tinyxml2::XMLPrinter convertisseur_xml_chaine;
  donnees.Print(&convertisseur_xml_chaine);
  String donnees_en_chaine=convertisseur_xml_chaine.CStr();
  Serial.println(donnees_en_chaine);
  int code_reponse=connexion_app_backend.POST(donnees_en_chaine);
  Serial.println(code_reponse);
  if(code_reponse!=-1 && code_reponse!=404){
    Serial.println("succes envoi");
    String reponse=connexion_app_backend.getString();
    connexion_app_backend.end();
    Serial.println(reponse);
    tinyxml2::XMLDocument dd;
    Serial.println("converting xml from string to exploitable xml document");
    tinyxml2::XMLError error=dd.Parse(reponse.c_str());
    if (error != tinyxml2::XML_SUCCESS) {
      Serial.println("Erreur XML :");
      Serial.println(dd.ErrorStr());
      return;
    }
    Serial.println("exploiting xml");
    tinyxml2::XMLElement * employee=dd.RootElement();
    tinyxml2::XMLElement *bdy=employee->FirstChildElement("S:Body");
    tinyxml2::XMLElement *res=bdy->FirstChildElement("ns2:getEmployeeResponse");
    tinyxml2::XMLElement *content=res->FirstChildElement("return");
    if(content!=nullptr){
      Serial.println("Access granted");
      tinyxml2::XMLDocument doc;
      tinyxml2::XMLDeclaration *entete_xml=doc.NewDeclaration("xml version=\"1.0\" encoding=\"utf-8\"");
      doc.InsertFirstChild(entete_xml);
      tinyxml2::XMLElement *envelop=doc.NewElement("soapenv:Envelope");
      envelop->SetAttribute("xmlns:soapenv","http://schemas.xmlsoap.org/soap/envelope/");
      envelop->SetAttribute("xmlns:web","http://WebServices.projet_service_web_soap.sem31.org/");
      tinyxml2::XMLElement *header = doc.NewElement("soapenv:Header");
      envelop->InsertEndChild(header);
      tinyxml2::XMLElement *body = doc.NewElement("soapenv:Body");
      envelop->InsertEndChild(body);
      tinyxml2::XMLElement *operation = doc.NewElement("web:insert_showup");
      tinyxml2::XMLElement *arg=doc.NewElement("arg0");
      tinyxml2::XMLElement *empp=doc.NewElement("employee_id");
      arg->InsertEndChild(empp);
      Serial.println("cloning to main doc tree");
      tinyxml2::XMLElement *employeeid=content->FirstChildElement("id");
      String look=employeeid->GetText();
      Serial.println("insert employee id in arg");
      empp->SetText(look.c_str());
      operation->InsertEndChild(arg);
      body->InsertEndChild(operation);
      doc.InsertEndChild(envelop);
      connexion_app_backend.setReuse(false);
      connexion_app_backend.begin("http://192.168.1.11:1003/showup");
      connexion_app_backend.addHeader("Content-Type","text/xml;charset=utf-8");
      connexion_app_backend.addHeader("SOAPAction","\"\"");
      tinyxml2::XMLPrinter convertisseur_xml_chaine;
      doc.Print(&convertisseur_xml_chaine);
      String envoi=convertisseur_xml_chaine.CStr();
      Serial.println(envoi);
      int res=connexion_app_backend.POST(envoi);
      Serial.println(connexion_app_backend.getString());
    }
    else{
      Serial.println("Employee inexistant avec cette carte RFID");
    }
  }
  connexion_app_backend.end();  
}
void setup() {
  // put your setup code here, to run once:
  Serial.begin(115200);
  SPI.begin();
  mfrc522.PCD_Init();
  WiFi.begin(ssid,password);
  while(WiFi.status()!=WL_CONNECTED){
    Serial.println("erreur de connexion wifi");
    delay(2000);
  }
  delay(2000);

}

void loop() {
  // put your main code here, to run repeatedly:
  identification_employee();

}
