package org.sem31.projet_service_web_soap.Repositories;


import org.sem31.projet_service_web_soap.entities.showup;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface showupRepository extends JpaRepository<showup,Integer> {

}
