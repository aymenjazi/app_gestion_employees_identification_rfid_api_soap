package org.sem31.projet_service_web_soap.WebServices;

import java.util.List;
import java.util.Optional;

import org.sem31.projet_service_web_soap.DTOs.employeeDTO;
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
public class employeeWS {
	@Autowired
	employeeRepository emprepo;
	@Autowired
	tagRFIDRepository tagrepo;
	@WebMethod
	public List<employee> getEmployees(){
		return emprepo.findAll();
	}
	@WebMethod
	public String archiverEmployee(@WebParam int id) {
		Optional<employee> op=emprepo.findById(id);
		if(op.isEmpty()) {
			return "employee inexistant";
		}
		employee e=op.get();
		e.setEtatActif(false);
		employee saved_employee=emprepo.save(e);
		if(saved_employee==null){
			return "Erreur d'archivage d'employee";
		}
		return "Archivage d'employee s'établie avec succés";
	}
	@WebMethod
	public String update(employee emp) {
		Optional<employee>op=emprepo.findById(emp.getId());
		if(op.isEmpty()) {
			return "Employée inexistant";
		}
		employee e=op.get();
		e.setNom(emp.getNom());
		e.setPrenom(e.getPrenom());
		e.setPassword(e.getPassword());
		e.setEmail(e.getEmail());
		e.setTel(e.getTel());
		employee updated_employee=emprepo.save(e);
		if(updated_employee==null) {
			return "Erreur de modification de l'employée";
		}
		return "Employée modifié avec succés";
	}
	@WebMethod
	public String insert(@WebParam employeeDTO emp) {
		if(emprepo.existsByEmail(emp.getEmail())) {
			return "adresse email utilisée";
		}
		else {
			if(emprepo.existsByTel(emp.getTel())) {
				return "telephone utilisée";
			}
		}
		employee made=new employee();
		made.setNom(emp.getNom());
		made.setPrenom(emp.getPrenom());
		made.setEmail(emp.getEmail());
		made.setPassword(emp.getPassword());
		tagRFID tag=tagrepo.findByTag(emp.getTag());
		if(tag.getEmp()!=null) {
			return "Carte RFID réservée";
		}
		made.setTag(tag);
		made.setTel(emp.getTel());
		employee e= emprepo.save(made);
		if(e==null){
			return "erreur d'ajout d'employée";
		}
		return "employee ajouté avec succés";
	}
	@WebMethod
	public employee getEmployee(@WebParam String id) {
		employee emp=emprepo.findByTagTag(id);
		if(emp==null) {
			System.out.println("Aucun employee trouvé");
		}
		else {
			System.out.println(emp.getNom()+" "+emp.getPrenom());
			System.out.println(emp.getTag().getTag());
		}
		return emp;
	}
	@WebMethod
	public employee getEmployeeByID(@WebParam int id) {
		Optional<employee> emp=emprepo.findById(id);
		if(emp.isEmpty()) {
			System.out.println("Aucun employee trouvé");
		}
		employee e=emp.get();
		System.out.println(e.getNom()+" "+e.getPrenom());
		return e;
	}
	
}