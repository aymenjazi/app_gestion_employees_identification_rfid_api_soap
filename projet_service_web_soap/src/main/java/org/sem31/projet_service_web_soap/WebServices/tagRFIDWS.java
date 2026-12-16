package org.sem31.projet_service_web_soap.WebServices;

import java.util.List;
import java.util.Optional;

import org.sem31.projet_service_web_soap.DTOs.tagRFIDDTO;
import org.sem31.projet_service_web_soap.Repositories.employeeRepository;
import org.sem31.projet_service_web_soap.Repositories.tagRFIDRepository;
import org.sem31.projet_service_web_soap.entities.employee;
import org.sem31.projet_service_web_soap.entities.tagRFID;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;

import jakarta.jws.WebMethod;
import jakarta.jws.WebParam;
import jakarta.jws.WebService;
@Component
@WebService
public class tagRFIDWS {
	@Autowired
	tagRFIDRepository tag_rfid_repository;
	@Autowired
	employeeRepository employeeRepo;
	@WebMethod
	public String ajoutCarte(@WebParam String tag) {
		if(tag_rfid_repository.existsByTag(tag)){
			return "carte existe";
		}
		tagRFID t=new tagRFID();
		t.setTag(tag);
		tagRFID ts=tag_rfid_repository.save(t);
		if(ts==null) {
			return "erreur de creation de tag";
		}
		return "tag is successfully added";
	}
	@WebMethod
	public List<tagRFID> listerTagDispo() {
		List<tagRFID> liste_dispo=tag_rfid_repository.findAllByEmpNull();
		return liste_dispo;
	}
	@WebMethod
	public String modifTag(@WebParam tagRFIDDTO tag) {
		Optional<tagRFID> tt=tag_rfid_repository.findById(tag.getId());
		if(tt.isEmpty()) {
			return "Tag n'existe pas";
		}
		tagRFID t=tt.get();
		t.setTag(tag.getTag());
		Optional<employee> emp=employeeRepo.findById(tag.getEmp_id());
		if(emp.isEmpty()) {
			return "employee n'existe pas";
		}
		employee e=emp.get();
		t.setEmp(e);
		tagRFID ts=tag_rfid_repository.save(t);
		if(ts==null) {
			return "erreur de modification de tag";
		}
		return "tag "+String.valueOf(ts.getId())+" is successfully updated";
	}

}