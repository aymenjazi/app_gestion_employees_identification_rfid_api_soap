package org.sem31.projet_service_web_soap.configurations;

import org.sem31.projet_service_web_soap.WebServices.employeeWS;
import org.sem31.projet_service_web_soap.WebServices.showupWS;
import org.sem31.projet_service_web_soap.WebServices.tagRFIDWS;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.CommandLineRunner;
import org.springframework.stereotype.Component;

import jakarta.annotation.PreDestroy;
import jakarta.xml.ws.Endpoint;
@Component
public class MyConfig implements CommandLineRunner {
	@Autowired
	employeeWS empWS;
	@Autowired
	tagRFIDWS tagws;
	@Autowired
	showupWS showws; 
	String urlemp="http://0.0.0.0:1001/employee";
	String urltag="http://0.0.0.0:1002/tagRFID";
	String urlshow="http://0.0.0.0:1003/showup";
	Endpoint endpoint1,endpoint2,endpoint3;

	@Override
	public void run(String... args) throws Exception {
		
		endpoint1=Endpoint.publish(urlemp,empWS);
		endpoint2=Endpoint.publish(urltag,tagws);
		endpoint3=Endpoint.publish(urlshow,showws);
		// TODO Auto-generated method stub
		
	}
	@PreDestroy
	public void stopSoapServer() {
		if(endpoint1!=null) {
			if(endpoint1.isPublished()) {
				endpoint1.stop();
			}
		}
		if(endpoint2!=null) {
			if(endpoint2.isPublished()) {
				endpoint2.stop();
			}
		}
		if(endpoint3!=null) {
			if(endpoint3.isPublished()) {
				endpoint3.stop();
			}
		}
	}

}
