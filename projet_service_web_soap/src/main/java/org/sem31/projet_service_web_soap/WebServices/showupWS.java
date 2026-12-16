package org.sem31.projet_service_web_soap.WebServices;

import java.util.List;
import java.util.Optional;

import org.sem31.projet_service_web_soap.DTOs.showupDTO;
import org.sem31.projet_service_web_soap.Repositories.employeeRepository;
import org.sem31.projet_service_web_soap.Repositories.showupRepository;
import org.sem31.projet_service_web_soap.entities.employee;
import org.sem31.projet_service_web_soap.entities.showup;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;

import jakarta.jws.WebMethod;
import jakarta.jws.WebParam;
import jakarta.jws.WebService;

@Component
@WebService
public class showupWS {
	@Autowired
	showupRepository shrepo;
	@Autowired
	employeeRepository emprepo;
	@WebMethod
	public String insert_showup(@WebParam showupDTO sh) {
		showup s=new showup();
		Optional<employee> e=emprepo.findById(sh.getEmployee_id());
		if(e.isEmpty()) {
			return "employee inexistant";
		}
		s.setEmp(e.get());
		showup ss=shrepo.save(s);
		if(ss==null) {
			return "erreur d'ajout de showup";
		}
		return "showup inséré avec succés";
	}
	@WebMethod
	public List<showup> lister_showups() {
		List<showup> liste=shrepo.findAll();
		return liste;
	}
}
